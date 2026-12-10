# Báo cáo thành viên v0 · Chốt điểm yếu & mục tiêu trước Vòng 2

- **Mã nhóm:** `TH6057`
- **Trạng thái:** Bản nháp v0 do **TB** khởi tạo từ dữ liệu hiện có (cập nhật đầy đủ số liệu `audit_report_r1.json` sau khi hoàn tất toàn bộ lượt K1/K2 vòng 1 của 4 phần việc L1–L4).
- **Quy ước đo thống nhất hai vòng:** Dùng cùng định nghĩa, đơn vị (`số lỗi hoặc cờ / 10 hộp`) và cơ sở so sánh giữa Vòng 1 và Vòng 2 để tính tỷ lệ đạt mục tiêu theo Rubric: `(vòng 2 − vòng 1) / (mục tiêu − vòng 1)`.

## 1. Bảng chốt chỉ số & mục tiêu Vòng 2 của 4 thành viên

| Thành viên | Phần việc tác giả | Chỉ số đo (cùng đơn vị 2 vòng) | Mốc Vòng 1 | Mục tiêu Vòng 2 | Hành động cải thiện cụ thể |
| --- | --- | --- | ---: | ---: | --- |
| **TB** | L2 (50 hộp) | Số cờ 7 luật `checks.py` (bản mới có `R_BUI`) trên bản tác giả (`cờ / 10 hộp`) | `0,20` (`1/50`) | `0,00` (`0/50`) | Chạy cổng QC `checks.py` (7 luật) trước khi Save `r2_L2_T.csv`; xác minh & xử lý dứt điểm ca ngược hướng `#14827` (`R_NGUOC`, `s02f07`) để đạt `0` cờ. |
| **TA** | L1 (75 hộp) | Số lỗi audit xác nhận từ K1 trên bản tác giả (`lỗi / 10 hộp`) | `3,73` (`28/75`, gồm 10 E2, 10 E8, 4 E1, 4 E4) | `1,00` *(chờ TA xác nhận)* | Kiểm đáy `z − h/2` với `ground_z`, bật `occluded=1` cho xe bị lan can/xe khác che, kiểm hướng đầu và phân loại xe máy/van chở hàng bằng camera. |
| **TC** | L3 (179 hộp) | Số cờ 7 luật `checks.py` trên bản tác giả (`cờ / 10 hộp`), cùng định nghĩa với TB | `7,71` (`138/179`: 66 `R_DAY` E2, 67 `R_BUI` E6, 4 `R_PTS`, 1 `R_MA`) | `0,50` (`≤ 4/78` hộp đầu vào `r1_L3_K2`) | Chạy cổng QC `checks.py` trước khi Save `r2_L3_T.csv`; hạ nguyên hộp ở view Side cho mọi cờ `R_DAY` (đáy lệch > 0,3 m); mở camera cho từng cờ `R_BUI`, xoá hộp ma trên bụi cây/hàng rào hoặc ghi lý do giữ. |
| **TD** | L4 (103 hộp) | *Chờ số liệu sau K1/K2 L4* (`lỗi / 10 hộp`) | *Chờ K1/K2* | *Chờ TD chốt* | *Chờ TD điền sau khi có kết quả kiểm L4.* |

## 2. Chi tiết phần tự đánh giá của TB (đã chốt trước Vòng 2)

- **Việc đã làm ở Vòng 1:**
  - Thiết lập môi trường Day 24 (`CVAT 2.84.0`, `cvat-sdk 2.84.0`), tạo **Task #54** cho L2, nạp 229 hộp pre-label PointPillars mặc định (`r0_L2.csv`), căn sửa thành 50 hộp (`r1_L2_T.csv`: xóa 182 hộp ma gồm 7 hộp xe ego + 175 cây/bụi/hàng rào; xoay 7 hộp ngược đầu E1; sửa 2 lớp Cyclist→Pedestrian; hạ đáy 21 hộp E2; đánh dấu 20 hộp `occluded=1`; thêm 3 `Bus` bị bỏ sót ≤ 30 m).
  - Hoàn tất lượt **K1 cho L1** (`r1_L1_K1.csv`), phát hiện và sửa **28 lỗi có bằng chứng** trong `audit_log_r1.csv` (10 E2, 4 E1 nặng, 4 E4 chính, 10 E8 nhẹ); lượt K2 của TC trên L1 (`r1_L1_K2.csv`) ghi nhận **0 lỗi còn tồn sau K1**.
  - Hoàn tất lượt **K2 cho L4** (`r1_L4_K2.csv`), phát hiện và sửa **37 lỗi có bằng chứng** trong `audit_log_r1.csv` (32 E6, 3 E1 nặng, 1 E3 `#4072`, 1 E4 `#4121` Car→Truck).
- **Điểm yếu có số của TB ở Vòng 1 (đo lại bằng `checks.py` 7 luật mới để thống nhất định nghĩa hai vòng):**
  - Trên bản tác giả `r1_L2_T.csv` (50 hộp), sau khi TC tắt `R_TAM`/`R_TRUC` và thay bằng `R_BUI`, số cờ là **1 cờ / 50 hộp (`0,20 cờ / 10 hộp`)**: duy nhất cờ `R_NGUOC` (E1) trên hộp `#14827` (`s02f07`, yaw 263,8° ngược chiều dãy xe `#14819`/`#14831`, cũng được TC ghi 1 dòng audit chờ phân xử).
- **Thay đổi sẽ thử ở Vòng 2:**
  - Chạy `ket-qua/checks.py` (cùng bản 7 luật mới) làm cổng QC ngay trước khi lưu `r2_L2_T.csv`, đối chiếu BEV + camera để xử lý dứt điểm ca `#14827` (`R_NGUOC`), đặt mục tiêu giảm từ **`0,20` xuống `0,00 cờ / 10 hộp`** (`0/50` hộp).
  - Ghi nhận lưu ý đổi vai ở Vòng 2: L2 đổi từ `(K1=TC, K2=TD)` sang `(K1=TD, K2=TC)`; TB đổi từ `(K1=L1, K2=L4)` sang `(K1=L4, K2=L1)`.

## 3. Ghi chú cho các thành viên khác

- **TA, TC, TD** vui lòng xác nhận hoặc cập nhật lại chỉ số & mục tiêu Vòng 2 của mình trong bảng Mục 1 trước khi bắt đầu Vòng 2.
- Sau khi gom đủ 16 snapshot vòng 1 và toàn bộ `audit_log_r1.csv`, **TB** sẽ chạy `scripts/audit_report.py` và bổ sung đầy đủ bảng tổng hợp lỗi theo tác giả / lỗi còn tồn sau K1 vào báo cáo này.
