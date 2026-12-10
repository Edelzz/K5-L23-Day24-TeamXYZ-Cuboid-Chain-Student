# TEAM · Day 24

- Mã nhóm thực hành: `TH6057`.
- Lớp: chờ xác nhận.
- Nhóm 4 người dùng mã vai TA, TB, TC và TD.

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

Tác giả giữ task trên máy của mình. K1 rồi K2 sang máy đó để kiểm và xuất snapshot. Mỗi người ghi một việc đã làm và một thay đổi sẽ thử ở vòng 2 trong báo cáo thành viên.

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
