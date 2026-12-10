# Quyết định nghiệm thu QC 5 · Nhóm TH6057

- **Phiên bản khóa v1 trước QC 5:** `r2_L1_K2.csv` (75 hộp), `r2_L2_K2.csv` (50 hộp), `r2_L3_K2.csv` (68 hộp), `r2_L4_K2.csv` (62 hộp) — tổng **255 cuboid** trên 24 frame, khóa tại mốc commit `1a083fa`, áp dụng `guideline_v1.md` và `schedule_r2.csv`.
- **Phạm vi kiểm:** Bán kính ngang ≤ 50 m theo tâm hộp, 5 lớp (`Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`).
- **Quyết định lô:** **HOLD**

## 1. Hạn ngạch lấy mẫu & kết quả kiểm

| Chỉ tiêu | Yêu cầu tối thiểu | Thực tế đạt được |
| --- | ---: | ---: |
| Tổng cuboid duy nhất trong mẫu (`qc5.csv`) | ≥ 60 | **60** (15/L cho cả L1–L4, seed `1159814286`) |
| Số hộp dải > 30–50 m | Có trong phạm vi | **36/60** |
| Số hộp lớp `Bus` / `Truck` | ≥ 1 nếu có | **7/60** |
| Số lỗi nặng trong mẫu cuboid | 0 | **0/60** (`0,0%`) |
| Số lỗi chính trong mẫu cuboid | ≤ 5% (≤ 3/60) | **0/60** (`0,0%`) |
| Số frame quét tìm E5 (`qc5-frames.csv`) | ≥ 1 frame/L (≥ 4) | **4/4** (`s02f55`, `s02f49`, `s04f04`, `s05f50`) |
| Tỷ lệ frame có E5 nặng (≤ 30 m) / chính (> 30–50 m) | 0 | **0/4** (`0,0%`) |
| Số ca mơ hồ chờ phân xử trong mẫu | 0 | **0** |

## 2. Căn cứ quyết định (theo thứ tự điều kiện QC 5)

1. **Điều kiện 1 (Phạm vi / phiên bản lô — HOLD):** Bộ 24 frame thực hành (`SEED 1159814286`) là bộ nhóm tự lấy mẫu, chưa có danh sách **6 frame khó do Coach chỉ định** và 3 đề xuất trong `cr_form.csv` đang ở trạng thái chờ Coach duyệt chính thức. Theo đúng thứ tự áp dụng của khuôn QC 5, khi phạm vi/danh sách frame khó của Coach chưa xác minh chính thức, nhóm ký **Hold** thay vì Release.
2. **Chất lượng kỹ thuật trên mẫu 60 hộp và 4 frame quét:** Đạt **0 lỗi nặng**, **0/60 lỗi chính (`0,0%` ≤ 5%)** và **0/4 frame sót E5**. Khi Coach xác nhận phạm vi và danh sách frame khó, nhóm đối chiếu lại với phạm vi đã kiểm. Nếu phạm vi thay đổi, quét bổ sung trước khi quyết định Release.
