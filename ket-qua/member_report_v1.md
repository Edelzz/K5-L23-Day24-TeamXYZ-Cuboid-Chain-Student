# Báo cáo thành viên v1 · Kết quả cải thiện Vòng 1 → Vòng 2

- **Mã nhóm:** `TH6057`
- **Nguồn số liệu:** 16 snapshot Vòng 1, 12 snapshot Vòng 2 (đủ 28 CSV), `audit_log_r1.csv` (157 dòng), `audit_log_r2.csv` (16 dòng), `checks.py` (7 luật thống nhất hai vòng), `scripts/audit_report.py`.
- **Công thức tính tỷ lệ đạt mục tiêu (Rubric):** `min(1, max(0, (vòng 2 − vòng 1) / (mục tiêu − vòng 1)))`.

## 1. Bảng đo hai vòng và mức đạt mục tiêu của 4 thành viên

| Thành viên | Phần việc (T) | Chỉ số đo thống nhất 2 vòng | Vòng 1 | Mục tiêu V2 | Vòng 2 | Tỷ lệ đạt | Giải thích & lưu ý đổi vai |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- |
| **TA** | L1 (75 hộp) | Lỗi audit K1 trên bản tác giả (`lỗi / 10 hộp`) | `3,73` (`28/75`) | `1,00` | `0,00` (`0/75`) | **100%** (`1,00`) | K1 đổi từ TB sang TC; TC xác nhận 0 lỗi mới trên 75 hộp (10 cờ `R_BUI` là vật thật gần cây). |
| **TB** | L2 (50 hộp) | Cờ 7 luật `checks.py` trên bản tác giả (`cờ / 10 hộp`) | `1,60` (`8/50`) | `1,40` | `1,40` (`7/50`) | **100%** (`1,00`) | Đã xoay `#14827` (`R_NGUOC` 1→0); 7 cờ `R_BUI` giữ nguyên có giải trình; K1/K2 đổi chỗ TD/TC. |
| **TC** | L3 (179 → 78 hộp) | Cờ 7 luật `checks.py` trên bản tác giả (`cờ / 10 hộp`) | `7,71` (`138/179`) | `0,50` | `2,18` (`17/78`) | **76,7%** (`0,767`) | Xử lý sạch 13/13 `R_DAY` (đáy), giảm mạnh từ 7,71 xuống 2,18; còn 17 cờ E6 (14 R_BUI, 2 R_MA, 1 R_PTS), còn 6 cờ sau K1 TA và 5 cờ sau K2 TD. |
| **TD** | L4 (103 → 67 hộp) | Cờ 7 luật `checks.py` trên bản tác giả (`cờ / 10 hộp`) | `3,01` (`31/103`) | `0,60` | `0,60` (`4/67`) | **100%** (`1,00`) | Vòng 1 có 30 R_BUI và 1 R_SIZE. Vòng 2 còn 4 R_BUI ở s05f29. TB xử lý các cờ ở K1. Mục tiêu 0,60 lấy từ báo cáo v1, hồ sơ v0 chưa ghi TD xác nhận trước Vòng 2. |

- **Trung bình tỷ lệ đạt mục tiêu toàn nhóm nếu Coach chấp nhận mốc của TD:** `(1,00 + 1,00 + 0,767 + 1,00) / 4 = 94,2%` → ước tính **`6,59 / 7,00`** điểm cải thiện.

## 2. Tóm tắt `scripts/audit_report.py` Vòng 2

- **Lỗi tác giả (`nguon_loi=T`):** TD: `5 E6` (các hộp ma bụi cây/hàng rào ở `s05f29` được TB bắt ở K1 vòng 2); TA, TB, TC: `0` lỗi tác giả mới ở Vòng 2.
- **Lỗi còn tồn sau K1 (`luot=3`):** K1 TB (trên L4): `2 E8` nhẹ do TA bổ sung ở K2 (`r2_L4_K2.csv`); K1 TC (trên L1), K1 TD (trên L2), K1 TA (trên L3): `0` lỗi nặng/chính còn tồn.
- **Hiệu quả cổng QC `checks.py` ở Vòng 2:** Tổng số lỗi audit giảm mạnh từ **157 dòng (Vòng 1)** xuống **16 dòng (Vòng 2)** (giảm **89,8%**), Vòng 2 có 14 dòng E6 và 2 dòng E8. Số dòng audit phản ánh các lỗi đã ghi trong từng vòng.
