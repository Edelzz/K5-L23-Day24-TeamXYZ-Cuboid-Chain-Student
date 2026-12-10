# TEAM · Day 24

- Tên nhóm: XYZ.
- Mã nhóm thực hành: `TH6057`.
- Lớp: L2-L3.
- Nhóm 4 người dùng mã vai TA, TB, TC và TD.

| Mã vai | Thành viên |
| --- | --- |
| TA | Nguyễn Văn Nhất |
| TB | Nguyễn Hữu Lộc |
| TC | Lê Minh Thắng |
| TD | Nguyễn Tiến Đạt |

| Phần việc | Tác giả | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 |
| --- | --- | --- | --- | --- | --- |
| L1 | TA | TB | TC | TC | TB |
| L2 | TB | TC | TD | TD | TC |
| L3 | TC | TD | TA | TA | TD |
| L4 | TD | TA | TB | TB | TA |

| Trách nhiệm | Thành viên | Đầu ra |
| --- | --- | --- |
| Guideline và mã lỗi | TA | `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv` |
| Gom audit và snapshot | TB | `audit_log_r1.csv`, `audit_log_r2.csv`, `snapshots/` và báo cáo thành viên |
| Sprint script và canh giờ | TC | `checks.py`, `script_report.md` |
| Nghiệm thu QC5 | TD | `qc5.csv`, `qc5-frames.csv`, `decision.md` hoặc `qc5.pdf` |

Mỗi thành viên chỉ truy cập CVAT local trên máy mình. Nhóm cần Coach xác nhận phương án chuyền bằng backup bên dưới trước khi dùng các lượt kiểm đó cho bài nộp. Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2 trong báo cáo thành viên.

## Bàn giao khi mỗi người dùng CVAT local riêng

1. Người kết thúc lượt bấm **Save**, xuất snapshot đúng tên theo lịch và dùng **Backup task** để tải ZIP đầy đủ từ đúng trạng thái vừa lưu. Gửi ZIP qua kênh riêng của nhóm. Commit CSV nhãn và audit vào `ket-qua/`.
2. Người nhận khôi phục ZIP thành một task riêng trên CVAT local, đặt tên theo phần việc và lượt. Kiểm đúng sáu mã frame, camera, số hộp và hình học so với CSV đầu vào rồi mới sửa. Ghi Task ID và Job ID theo từng máy trong `session.md`.
3. Xuất CSV kiểm tra ngay sau khi khôi phục. Nếu CVAT cấp ID mới, lập bảng đối chiếu **frame + lớp + tọa độ, kích thước và yaw** giữa CSV đầu vào và CSV kiểm tra. Khi có nhiều hộp trùng nhau, xác minh thủ công. Ghi `box_id` theo **snapshot đầu vào mà audit tham chiếu**, dùng bảng đối chiếu để tìm hộp trên task local. Với vật bị thiếu chưa có hộp ở bản đầu vào, để trống `box_id` và ghi vị trí trong bằng chứng.
4. Kiểm, sửa và ghi audit, sau đó **Save**, xuất snapshot lượt mình và tạo backup mới cho người tiếp theo. K2 nhận bản đã qua K1. Vòng 2 bắt đầu từ backup K2 vòng 1 và áp dụng cổng QC theo lịch vòng 2. Giữ các CSV đầu vào đã bàn giao để kết quả audit truy ngược được.

| Chặng L4 vòng 1 | Người gửi → Người nhận | Bộ bàn giao |
| --- | --- | --- |
| Tác giả → K1 | TD → TA | `L4_T_task_backup.zip` và `r1_L4_T.csv` đã có trên main |
| K1 → K2 | TA → TB | `L4_K1_task_backup.zip`, `r1_L4_K1.csv` và audit lượt 2 |
| K2 → hồ sơ vòng 1 | TB → nhóm | Backup K2 giữ riêng, `r1_L4_K2.csv` và audit lượt 3 |

## Bắt đầu phần việc của mình

1. Đối chiếu mã vai với [lịch vòng 1](schedule.csv). Mỗi phần dùng sáu mã frame của dòng tương ứng trong cả hai vòng. Đây là bộ frame tự chọn để thực hành.
2. Trong PowerShell ở gốc repo, thay `L2` bằng phần việc mình làm tác giả. Lệnh tạo tệp sáu frame riêng để dùng cho Day 14.

   ```powershell
   $Part = 'L2'
   $Assignment = Import-Csv ket-qua/schedule.csv | Where-Object lat -eq $Part
   New-Item -ItemType Directory -Force local | Out-Null
   ($Assignment.frames -split ' ') | Set-Content -Encoding utf8 "local/frames_$Part.txt"
   ```

3. Dùng thư mục `Data-VF` chứa trực tiếp các `sequence_*` trên máy của mình. Làm bước kiểm setup, mở hoặc tạo task, kiểm sáu frame và ảnh camera, rồi xuất r0 trước khi sửa hộp. [Lệnh tạo task và pre-label](../ngay-24/lab-24.md#t1t3--chia-lượt-và-xuất-snapshot)
4. Dùng [guideline v0](guideline_v0.md) khi sửa và lưu. Báo cho TB task ID và tên snapshot, rồi chuyền đúng người theo [lịch vòng 1](schedule.csv) hoặc [lịch vòng 2](schedule_r2.csv). [Mốc giờ và hồ sơ phiên](session.md)
