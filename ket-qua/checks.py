"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# Add at least three rule_* functions. Each returns a list of error codes.


# ---------------------------------------------------------------------------
# Luat moi cua nhom (TC). Moi ham nhan (box, ctx) va tra ve danh sach ma loi.
# Nguong ghi o dau ham de de chinh khi doc audit.
# ---------------------------------------------------------------------------

OVERLAP_IOU = 0.30      # E6 hop trung: BEV-IoU voi hop khac cung frame
AXIS_DEG = 30.0         # E1 lech huong: truc cum diem lech yaw qua 30 do
AXIS_MIN_PTS = 30
CENTER_OUT_FRAC = 0.20  # E7 lech tam: >20% diem vat (vung noi 1 m) nam ngoai hop
CENTER_MIN_PTS = 20
GHOST_LOW_FRAC = 0.80   # E6 hop ma: >80% diem trong hop sat day hop
REVERSE_RADIUS = 12.0   # E1 nguoc dau: so voi xe cung lan trong 12 m
BUI_AROUND = 0.5        # E6 bui cay/hang rao: diem vat the sat quanh hop / diem trong hop
BUI_ABOVE = 0.3         # E6 tan cay: diem ngay tren nap hop / diem trong hop
BUI_MAX_INSIDE = 300    # hop qua nhieu diem thi la vat that, bo qua


def _corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    l, w = box["l"] / 2, box["w"] / 2
    return [(box["x"] + c * dx - s * dy, box["y"] + s * dx + c * dy)
            for dx, dy in ((l, w), (-l, w), (-l, -w), (l, -w))]


def _clip(subject, clipper):
    """Sutherland-Hodgman: giao hai da giac loi (dinh nguoc chieu kim dong ho)."""
    out = subject
    for i in range(len(clipper)):
        a, b = clipper[i], clipper[(i + 1) % len(clipper)]
        inside = lambda p: (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) >= 0
        src, out = out, []
        for j in range(len(src)):
            p, q = src[j], src[(j + 1) % len(src)]
            if inside(q):
                if not inside(p):
                    out.append(_cross(p, q, a, b))
                out.append(q)
            elif inside(p):
                out.append(_cross(p, q, a, b))
        if not out:
            break
    return out


def _cross(p, q, a, b):
    x1, y1, x2, y2 = p[0], p[1], q[0], q[1]
    x3, y3, x4, y4 = a[0], a[1], b[0], b[1]
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return x1 + t * (x2 - x1), y1 + t * (y2 - y1)


def _area(poly):
    return abs(sum(poly[i][0] * poly[i - 1][1] - poly[i - 1][0] * poly[i][1]
                   for i in range(len(poly)))) / 2


def bev_iou(a, b):
    inter = _clip(_corners(a), _corners(b))
    inter = _area(inter) if len(inter) >= 3 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0 else 0.0


def _object_points(box, ctx, margin):
    """Diem tren mat duong trong vung hop noi rong `margin` m (bo diem nen)."""
    u, v = ctx.footprint(box)
    ground = ctx.ground_z(box)
    floor = (ground if ground is not None else box["z"] - box["h"] / 2) + 0.25
    z = ctx.points[:, 2]
    keep = ((u <= box["l"] / 2 + margin) & (v <= box["w"] / 2 + margin)
            & (z > floor) & (z <= box["z"] + box["h"] / 2 + 0.3))
    return ctx.points[keep], u[keep], v[keep]


def _angle_diff(a, b, period):
    d = (a - b) % period
    return min(d, period - d)


def rule_overlap(box, ctx):
    # Hai hop chong BEV-IoU > 0.3 thuong la hop trung tu pre-label: co hop it diem hon.
    mine = len(ctx.points_in_box(box))
    for other in ctx.neighbors(box, box["l"] + other_max_len(ctx)):
        if bev_iou(box, other) > OVERLAP_IOU:
            theirs = len(ctx.points_in_box(other))
            if mine < theirs or (mine == theirs and box["id"] > other["id"]):
                return ["E6"]
    return []


def other_max_len(ctx):
    return max((b["l"] for b in ctx.boxes), default=0.0)


def thu_truc(box, ctx):
    # DA TAT sau do vong 1: 19 co, 0 khop audit (xe chi quet 2 mat -> truc PCA lech).
    # Xe dai: truc chinh cua cum diem (PCA tren mat phang) lech yaw > 30 do.
    if box["cls"] not in ("Car", "Truck", "Bus"):
        return []
    pts, _, _ = _object_points(box, ctx, 0.3)
    if len(pts) < AXIS_MIN_PTS:
        return []
    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    vals, vecs = np.linalg.eigh(np.cov(xy.T))
    if vals[1] < 2.5 * max(vals[0], 1e-6):   # cum diem tron, khong ro truc
        return []
    axis = math.atan2(vecs[1, 1], vecs[0, 1])
    return ["E1"] if math.degrees(_angle_diff(axis, box["yaw"], math.pi)) > AXIS_DEG else []


def thu_tam(box, ctx):
    # DA TAT sau do vong 1: 107 co, 0 khop audit (diem xe ben canh, cot, cay roi vao vung noi 1 m).
    # Nhieu diem cua vat nam sat ngoai hop: hop lech tam hoac qua nho.
    pts, u, v = _object_points(box, ctx, 1.0)
    if len(pts) < CENTER_MIN_PTS:
        return []
    outside = (u > box["l"] / 2) | (v > box["w"] / 2)
    return ["E7"] if outside.mean() > CENTER_OUT_FRAC else []


def rule_ma(box, ctx):
    # Hop ma: gan nhu moi diem trong hop nam sat day (mat duong, via he).
    pts = ctx.points_in_box(box)
    if len(pts) < 5 or box["h"] < 0.8:
        return []
    bottom = box["z"] - box["h"] / 2
    low = np.count_nonzero(pts[:, 2] <= bottom + 0.3) / len(pts)
    return ["E6"] if low > GHOST_LOW_FRAC else []


def rule_nguoc(box, ctx):
    # Xe cung lan (song song, lech ngang < 2 m) ma huong nguoc 180 do voi da so xe ben canh.
    if box["cls"] not in ("Car", "Truck", "Bus"):
        return []
    votes = []
    for other in ctx.neighbors(box, REVERSE_RADIUS):
        if other["cls"] not in ("Car", "Truck", "Bus"):
            continue
        if math.degrees(_angle_diff(other["yaw"], box["yaw"], math.pi)) > 15:
            continue
        dx, dy = other["x"] - box["x"], other["y"] - box["y"]
        lateral = abs(-math.sin(box["yaw"]) * dx + math.cos(box["yaw"]) * dy)
        if lateral < 2.0:
            votes.append(math.degrees(_angle_diff(other["yaw"], box["yaw"], 2 * math.pi)) > 90)
    return ["E1"] if len(votes) >= 2 and sum(votes) > len(votes) / 2 else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)



def rule_bui(box, ctx):
    # Hop ma tren bui cay, hang rao, tan cay (E6 hay gap nhat o vong 1: 36/70 dong audit).
    # Xe that dung rieng tren mat duong: quanh hop gan nhu trong, tren nap hop khong co diem.
    # Bui cay/hang rao lien tuc: diem tran ra vung noi 1 m quanh hop hoac co tan cay phia tren.
    pts = ctx.points
    z = pts[:, 2]
    u, v = ctx.footprint(box)
    ground = ctx.ground_z(box)
    floor = (ground if ground is not None else box["z"] - box["h"] / 2) + 0.3
    top = box["z"] + box["h"] / 2
    in_fp = (u <= box["l"] / 2) & (v <= box["w"] / 2)
    inside = int(np.count_nonzero(in_fp & (z > floor) & (z <= top)))
    if inside >= BUI_MAX_INSIDE:
        return []
    other = np.zeros(len(pts), dtype=bool)
    for o in ctx.neighbors(box, box["l"] + 8):
        ou, ov = ctx.footprint(o)
        other |= ((ou <= o["l"] / 2 + 0.2) & (ov <= o["w"] / 2 + 0.2)
                  & (np.abs(z - o["z"]) <= o["h"] / 2 + 0.2))
    ring = (u <= box["l"] / 2 + 1) & (v <= box["w"] / 2 + 1) & ~in_fp & ~other
    around = int(np.count_nonzero(ring & (z > floor) & (z <= top + 0.5)))
    above = int(np.count_nonzero(in_fp & (z > top) & (z < top + 3)))
    if around / (inside + 1) > BUI_AROUND or above / (inside + 1) > BUI_ABOVE:
        return ["E6"]
    return []


if __name__ == "__main__":
    main()
