# Báo cáo thành viên v0 · Chốt điểm yếu & mục tiêu trước Vòng 2

- **Mã nhóm:** `TH6057`
- **Trạng thái:** Đã đạt mốc `python -m labkit --checkpoint round-1` (đủ 16 snapshot vòng 1). Đã tổng hợp số liệu từ `scripts/audit_report.py` (chờ TA bổ sung dòng audit K2 L3 và TD/TA xác nhận mục tiêu Vòng 2).
- **Quy ước đo thống nhất hai vòng:** Dùng cùng định nghĩa, đơn vị (`số lỗi hoặc cờ / 10 hộp`) và cơ sở so sánh giữa Vòng 1 và Vòng 2 để tính tỷ lệ đạt mục tiêu theo Rubric: `(vòng 2 − vòng 1) / (mục tiêu − vòng 1)`.

## 1. Bảng chốt chỉ số & mục tiêu Vòng 2 của 4 thành viên

| Thành viên | Phần việc tác giả | Chỉ số đo (cùng đơn vị 2 vòng) | Mốc Vòng 1 | Mục tiêu Vòng 2 | Hành động cải thiện cụ thể |
| --- | --- | --- | ---: | ---: | --- |
| **TB** | L2 (50 hộp) | Số cờ 7 luật `checks.py` (bản mới có `R_BUI`) trên bản tác giả (`cờ / 10 hộp`) | `1,60` (`8/50`: 7 `R_BUI`, 1 `R_NGUOC`) | `1,40` (`≤ 7/50`) | Chạy cổng QC `checks.py` (7 luật) trước khi Save `r2_L2_T.csv`; xử lý dứt điểm cờ hướng `R_NGUOC` (`#14827`, `s02f07`), bổ sung `occluded=1` (`#14839`, `#14840` theo K2 TD) và kiểm tra/giải trình từng cờ `R_BUI`. |
| **TA** | L1 (75 hộp) | Số lỗi audit xác nhận từ K1 trên bản tác giả (`lỗi / 10 hộp`) | `3,73` (`28/75`, gồm 10 E2, 10 E8, 4 E1, 4 E4) | `1,00` *(chờ TA xác nhận)* | Kiểm đáy `z − h/2` với `ground_z`, bật `occluded=1` cho xe bị lan can/xe khác che, kiểm hướng đầu và phân loại xe máy/van chở hàng bằng camera. |
| **TC** | L3 (179 hộp) | Số cờ 7 luật `checks.py` trên bản tác giả (`cờ / 10 hộp`), cùng định nghĩa với TB | `7,71` (`138/179`: 66 `R_DAY` E2, 67 `R_BUI` E6, 4 `R_PTS`, 1 `R_MA`) | `0,50` (`≤ 4/78` hộp đầu vào `r1_L3_K2`) | Chạy cổng QC `checks.py` trước khi Save `r2_L3_T.csv`; hạ nguyên hộp ở view Side cho mọi cờ `R_DAY` (đáy lệch > 0,3 m); mở camera cho từng cờ `R_BUI`, xoá hộp ma trên bụi cây/hàng rào hoặc ghi lý do giữ. |
| **TD** | L4 (103 hộp) | *Chờ số liệu sau K1/K2 L4* (`lỗi / 10 hộp`) | *Chờ K1/K2* | *Chờ TD chốt* | *Chờ TD điền sau khi có kết quả kiểm L4.* |

## 2. Chi tiết phần tự đánh giá của TB (đã chốt trước Vòng 2)

- **Việc đã làm ở Vòng 1:**
  - Thiết lập môi trường Day 24 (`CVAT 2.84.0`, `cvat-sdk 2.84.0`), tạo **Task #54** cho L2, nạp 229 hộp pre-label PointPillars mặc định (`r0_L2.csv`), căn sửa thành 50 hộp (`r1_L2_T.csv`: xóa 182 hộp ma gồm 7 hộp xe ego + 175 cây/bụi/hàng rào; xoay 7 hộp ngược đầu E1; sửa 2 lớp Cyclist→Pedestrian; hạ đáy 21 hộp E2; đánh dấu 20 hộp `occluded=1`; thêm 3 `Bus` bị bỏ sót ≤ 30 m).
  - Hoàn tất lượt **K1 cho L1** (`r1_L1_K1.csv`), phát hiện và sửa **28 lỗi có bằng chứng** trong `audit_log_r1.csv` (10 E2, 4 E1 nặng, 4 E4 chính, 10 E8 nhẹ); lượt K2 của TC trên L1 (`r1_L1_K2.csv`) ghi nhận **0 lỗi còn tồn sau K1**.
  - Hoàn tất lượt **K2 cho L4** (`r1_L4_K2.csv`), phát hiện và sửa **37 lỗi có bằng chứng** trong `audit_log_r1.csv` (32 E6, 3 E1 nặng, 1 E3 `#4072`, 1 E4 `#4121` Car→Truck).
- **Điểm yếu có số của TB ở Vòng 1 (đo lại bằng `checks.py` 7 luật đã sửa lỗi CLI để thống nhất định nghĩa hai vòng):**
  - Trên bản tác giả `r1_L2_T.csv` (50 hộp), bản 7 luật đầy đủ gắn **8 cờ / 50 hộp (`1,60 cờ / 10 hộp`)**: **1 cờ `R_NGUOC` (E1)** trên `#14827` (`s02f07`, yaw 263,8° ngược chiều dãy xe `#14819`/`#14831`, được TC K1 và TD K2 ghi chờ phân xử) và **7 cờ `R_BUI` (E6)** trên các vật thể thật nằm gần hàng cây/dải phân cách (`#14816`, `#14831`, `#14868`, `#14894`, `#14932`, `#15012`, `#15016`).
  - Lượt K2 của TD trên L2 cũng ghi nhận thêm **2 lỗi `E8` nhẹ** (thiếu `occluded=1` ở `#14839` và `#14840`, `s02f49`).
- **Thay đổi sẽ thử ở Vòng 2:**
  - Dùng `r1_L2_K2.csv` (đã cập nhật `occluded=1` cho `#14839`, `#14840`) làm đầu vào, chạy `ket-qua/checks.py` (cùng bản 7 luật) làm cổng QC trước khi lưu `r2_L2_T.csv`, xử lý dứt điểm `#14827` (`R_NGUOC`) và kiểm tra/giải trình rõ 7 cờ `R_BUI`, đặt mục tiêu giảm từ **`1,60` xuống `≤ 1,40 cờ / 10 hộp`** (`≤ 7/50` hộp).
  - Ghi nhận lưu ý đổi vai ở Vòng 2: L2 đổi từ `(K1=TC, K2=TD)` sang `(K1=TD, K2=TC)`; TB đổi từ `(K1=L1, K2=L4)` sang `(K1=L4, K2=L1)`.

## 3. Tóm tắt `audit_report.py` Vòng 1 (hiện có 102 dòng trong `audit_log_r1.csv`)

- **Lỗi tác giả (`nguon_loi=T`):** TA: 10 E8; TB: 1 E1 (`#14827`, chờ phân xử); TD: 1 E3 (`#4072`). *(Các lỗi còn lại có `nguon_loi=PL` xuất phát từ pre-label PointPillars).*
- **Lỗi còn tồn sau K1 (`luot=3`, `nguon_loi` thuộc `T/PL`):**
  - K1 TA (trên L4): 32 E6, 3 E1, 1 E3, 1 E4 (tổng 37 lỗi do TB bắt ở K2).
  - K1 TC (trên L2): 1 E1 (`#14827` chờ phân xử), 2 E8 (`#14839`, `#14840`).
  - K1 TB (trên L1): **0 lỗi còn tồn** sau khi TC kiểm K2 (`r1_L1_K2.csv`).
  - K1 TD (trên L3): *chờ TA bổ sung các dòng audit K2 L3.*

## 4. Ghi chú cho các thành viên khác

- **TA và TD** vui lòng xác nhận hoặc cập nhật lại chỉ số & mục tiêu Vòng 2 của mình trong bảng Mục 1 trước khi bắt đầu Vòng 2.
