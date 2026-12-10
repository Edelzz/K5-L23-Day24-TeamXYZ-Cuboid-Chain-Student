# Báo cáo thành viên v0 · Chốt điểm yếu & mục tiêu trước Vòng 2

- **Mã nhóm:** `TH6057`
- **Trạng thái:** Bản nháp v0 do **TB** khởi tạo từ dữ liệu hiện có (cập nhật đầy đủ số liệu `audit_report_r1.json` sau khi hoàn tất toàn bộ lượt K1/K2 vòng 1 của 4 phần việc L1–L4).
- **Quy ước đo thống nhất hai vòng:** Dùng cùng định nghĩa, đơn vị (`số lỗi hoặc cờ / 10 hộp`) và cơ sở so sánh giữa Vòng 1 và Vòng 2 để tính tỷ lệ đạt mục tiêu theo Rubric: `(vòng 2 − vòng 1) / (mục tiêu − vòng 1)`.

## 1. Bảng chốt chỉ số & mục tiêu Vòng 2 của 4 thành viên

| Thành viên | Phần việc tác giả | Chỉ số đo (cùng đơn vị 2 vòng) | Mốc Vòng 1 | Mục tiêu Vòng 2 | Hành động cải thiện cụ thể |
| --- | --- | --- | ---: | ---: | --- |
| **TB** | L2 (50 hộp) | Số cờ 8 luật `checks.py` trên bản tác giả (`cờ / 10 hộp`) | `1,80` (`9/50`) | `0,40` (`≤ 2/50`) | Chạy cổng QC `checks.py` trước khi Save ở Vòng 2; xử lý dứt điểm cờ hướng `R_NGUOC` (`#14827`), `R_TRUC` (`#15016`) và rà soát toàn bộ cờ lệch tâm `R_TAM` bằng BEV + camera. |
| **TA** | L1 (75 hộp) | Số lỗi audit xác nhận từ K1 trên bản tác giả (`lỗi / 10 hộp`) | `3,73` (`28/75`, gồm 10 E2, 10 E8, 4 E1, 4 E4) | `1,00` *(chờ TA xác nhận)* | Kiểm đáy `z − h/2` với `ground_z`, bật `occluded=1` cho xe bị lan can/xe khác che, kiểm hướng đầu và phân loại xe máy/van chở hàng bằng camera. |
| **TC** | L3 (179 hộp) | *Chờ số liệu sau K1/K2 L3* (`lỗi / 10 hộp`) | *Chờ K1/K2* | *Chờ TC chốt* | *Chờ TC điền sau khi có kết quả kiểm L3.* |
| **TD** | L4 (103 hộp) | *Chờ số liệu sau K1/K2 L4* (`lỗi / 10 hộp`) | *Chờ K1/K2* | *Chờ TD chốt* | *Chờ TD điền sau khi có kết quả kiểm L4.* |

## 2. Chi tiết phần tự đánh giá của TB (đã chốt trước Vòng 2)

- **Việc đã làm ở Vòng 1:**
  - Thiết lập môi trường Day 24 (`CVAT 2.84.0`, `cvat-sdk 2.84.0`), tạo **Task #54** cho L2, nạp 229 hộp pre-label PointPillars mặc định (`r0_L2.csv`), căn sửa thành 50 hộp (`r1_L2_T.csv`: xóa 182 hộp ma gồm 7 hộp xe ego + 175 cây/bụi/hàng rào; xoay 7 hộp ngược đầu E1; sửa 2 lớp Cyclist→Pedestrian; hạ đáy 21 hộp E2; đánh dấu 20 hộp `occluded=1`; thêm 3 `Bus` bị bỏ sót ≤ 30 m).
  - Hoàn tất lượt **K1 cho L1** (`r1_L1_K1.csv`), phát hiện và sửa **28 lỗi có bằng chứng** trong `audit_log_r1.csv` (10 E2, 4 E1 nặng, 4 E4 chính, 10 E8 nhẹ).
- **Điểm yếu có số của TB ở Vòng 1:**
  - Khi chạy bộ 8 luật `ket-qua/checks.py` của nhóm lên `r1_L2_T.csv` (50 hộp), bản tác giả của TB đã sạch hoàn toàn 3 luật starter (`0/50` cờ `R_DAY`/`R_SIZE`/`R_PTS`), nhưng vẫn còn **9 cờ / 50 hộp (`1,80 cờ / 10 hộp`)** ở các luật hình học sâu hơn: **7 cờ `R_TAM` (E7)** (`#14815`, `#14818`, `#14831`, `#15037`, `#14894`, `#14932`, `#15012`), **1 cờ `R_NGUOC` (E1)** (`#14827` đỗ ngược chiều dãy xe ở `s02f07`), và **1 cờ `R_TRUC` (E1)** (`#15016` ở `s03f58`).
  - Ngoài ra, ở vai trò K1 cho L1, TB vẫn cần theo dõi tỷ lệ lỗi còn tồn sau K1 khi TC hoàn tất K2 cho L1.
- **Thay đổi sẽ thử ở Vòng 2:**
  - Chạy `ket-qua/checks.py` ngay trước khi chốt bản `r2_L2_T.csv` (cổng QC) và kiểm tra từng cờ bằng BEV + camera để xử lý hết lỗi thật (`#14827` và các hộp lệch tâm `R_TAM`) hoặc ghi giải trình rõ cho cờ nhầm, hướng tới mục tiêu giảm từ **`1,80` xuống `≤ 0,40 cờ / 10 hộp`** (`≤ 2/50` hộp).
  - Ghi nhận lưu ý đổi vai ở Vòng 2: L2 đổi từ `(K1=TC, K2=TD)` sang `(K1=TD, K2=TC)`; TB đổi từ `(K1=L1, K2=L4)` sang `(K1=L4, K2=L1)`.

## 3. Ghi chú cho các thành viên khác

- **TA, TC, TD** vui lòng xác nhận hoặc cập nhật lại chỉ số & mục tiêu Vòng 2 của mình trong bảng Mục 1 trước khi bắt đầu Vòng 2.
- Sau khi gom đủ 16 snapshot vòng 1 và toàn bộ `audit_log_r1.csv`, **TB** sẽ chạy `scripts/audit_report.py` và bổ sung đầy đủ bảng tổng hợp lỗi theo tác giả / lỗi còn tồn sau K1 vào báo cáo này.
