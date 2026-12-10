# Hồ sơ phiên Day 24

Nhóm tự chọn bộ frame này để thực hành trong lúc chưa nhận được gói từ Coach. Khi Coach cấp danh sách hoặc xác nhận dùng bộ này, cập nhật nguồn và trạng thái trước khi nộp.

| Mục | Ghi nhận |
| --- | --- |
| Mã nhóm thực hành và lớp | `TH6057`, lớp chờ xác nhận |
| SEED thực hành | `1159814286`, nhóm tự chọn |
| SHA256 danh sách frame | `6c76a231ba0d5fc203b88dd9419a36280624244177649bee5fc58e192af45080` |
| Thành viên và vai | [Phân công TA–TD](TEAM.md) |
| Dữ liệu | Đã đọc 300 BIN LiDAR trong 5 sequence bằng bộ đọc của lab, tổng 19.598.028 điểm có giá trị hữu hạn. Tệp ảnh ở 7 góc camera khớp timestamp LiDAR. Bộ thực hành có 24 frame khác nhau, chia đều bốn phần. |

| Phần việc | Máy tác giả | Mã frame theo thứ tự lấy mẫu | Task ID CVAT |
| --- | --- | --- | --- |
| L1 | TA | `s04f56 s02f55 s05f40 s05f24 s04f24 s03f23` | Task 30, Job 34 |
| L2 | TB | `s03f58 s03f24 s03f37 s02f49 s02f07 s03f33` | `54` (`D14-DAY24-TH6057-L2-A`, máy TB) |
| L3 | TC | `s04f04 s04f54 s02f50 s04f34 s01f37 s02f28` | Chờ tạo hoặc xác nhận task |
| L4 | TD | `s03f29 s02f26 s05f29 s05f09 s01f53 s05f50` | Task `34`, Job `34` trên máy TD (`D14-DAY24-TH6057-L4-A`) |

Nhóm lấy mẫu đều, không hoàn lại bằng `random.Random(1159814286).sample(sorted(frame_ids), 24)` trên 300 mã VF. Mỗi mã dùng chỉ số từ 0 theo tên BIN tăng dần trong mỗi sequence. Lưu thứ tự lấy mẫu trong `local/frames.txt` và tách các tệp `local/frames_L1.txt` đến `local/frames_L4.txt`. Vòng 2 dùng lại danh sách và thứ tự thành viên.

TA dùng `s04f56` và `s02f55` để thử guideline khi task thực hành L1 mở được. Danh sách frame khó cho QC5 chờ Coach chỉ định.

TA đã đối chiếu LiDAR và bảy camera ngoài CVAT trên hai frame. Ở `s04f56`, đèn hậu của sedan đỏ trong `cam03` là bằng chứng kiểm hướng đầu. Ở `s02f55`, `cam06` cho thấy lan can che phần thấp của sedan ở làn đối diện, dùng để thử quy tắc che khuất. Hộp, góc lệch và đáy sẽ được đo trong task L1.

TA đã đóng gói dữ liệu L1 gồm 6 PCD và 42 ảnh camera để nhập CVAT. PointPillars cấu hình mặc định sinh 198 hộp gợi ý trên sáu frame, gồm 145 Car, 41 Cyclist và 12 Pedestrian. Ba luật mẫu gắn cờ 68 hộp để kiểm, gồm 66 cờ E2, 1 cờ E3 và 4 cờ E6. Một hộp có thể nhận nhiều cờ.

Đã xuất [r0 L1](snapshots/r0_L1.csv) với 198 hộp trước lượt tác giả. Trên Job 34, TA loại 5 hộp, chỉnh 2 hộp và bổ sung 1 hộp Bus. Lượt rà bổ sung đối chiếu ảnh camera và LiDAR theo từng hộp, rồi loại thêm 109 hộp thừa. Khi chốt lượt tác giả, TA loại thêm 10 hộp. Đã xuất [snapshot TA vòng 1](snapshots/r1_L1_T.csv) từ trạng thái Job 34 lưu lúc 16:05 ngày 10/12/2026 (UTC+7), gồm 75 hộp trên đủ sáu frame. Lượt K1 của L1 theo lịch do TB thực hiện.

TB đã tạo task L2 (Task ID `54`, `D14-DAY24-TH6057-L2-A`) trên CVAT local `2.84.0` gồm 6 PCD và 42 ảnh camera, nạp pre-label PointPillars cấu hình mặc định (229 hộp: 129 Car, 74 Cyclist, 26 Pedestrian; bỏ qua 0) và xuất `ket-qua/snapshots/r0_L2.csv`. Ba luật mẫu gắn 107 cờ trên 102 hộp duy nhất, gồm 99 cờ E2, 7 cờ E6 và 1 cờ E3 (phân bố theo frame: `s02f07`: 10, `s02f49`: 29, `s03f24`: 13, `s03f33`: 22, `s03f37`: 19, `s03f58`: 14) để ưu tiên soát ở lượt tác giả T3.

```powershell
python scripts/session.py local/frames.txt TA TB TC TD --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt TA TB TC TD --round 2 --out ket-qua/schedule_r2.csv
```

| Giờ | Việc và mốc bàn giao |
| --- | --- |
| 14:00–14:45 | TB chốt phiên, TA dẫn nhóm thử guideline trên hai frame, mỗi tác giả tạo hoặc mở task và xuất r0. |
| 14:45–15:30 | Tác giả, K1 rồi K2 làm lần lượt, mỗi lượt 15 phút. Bấm Save và xuất CSV trước khi chuyền. TB gom nhật ký và 12 snapshot vòng 1. |
| 15:30–16:30 | TC tích hợp ít nhất 6 luật và đo trên hai snapshot đầu vào của từng phần. TB tổng hợp lỗi và chỉ số từng người. TA trình ít nhất 3 đề xuất, ghi mã được Coach duyệt vào changelog v1. |
| 16:30–17:10 | Giữ tác giả và frame, đổi K1/K2. Sau mỗi lượt, chạy script, xử lý cờ hoặc ghi lý do giữ. TB gom 12 snapshot vòng 2. |
| 17:10–17:35 | TD khóa bốn bản K2 vòng 2, lấy mẫu ít nhất 60 hộp, quét ít nhất một frame mỗi phần và ghi quyết định QC5. Dùng cùng bộ K2 khi Coach đối chiếu Gold. |
| 17:35–18:00 | Trình bày 5 slide, hoàn thiện hồ sơ và làm exit ticket cá nhân. |

**L4 · Lượt tác giả.** Task 34 có đủ sáu frame và bảy ảnh camera mỗi frame. Bản r0 có 203 hộp PointPillars. Lượt tác giả xóa tổng cộng 101 hộp và bổ sung xe buýt ở `s03f29`. Lần rà cuối dùng các frame liền kề và ảnh chiếu LiDAR theo khoảng cách, xóa 6 hộp và chỉnh 5 hộp. Snapshot cập nhật có 103 hộp. Script mẫu còn cờ E3 ở hộp `9968`, frame `s05f09`. Đáy đã được chỉnh theo mặt đường LiDAR. Chiều dài còn chờ phân xử vì sedan gần che cụm điểm phía sau trong ảnh camera. [Bản r0](snapshots/r0_L4.csv) · [Snapshot sau lượt tác giả](snapshots/r1_L4_T.csv)

**L4 · Bàn giao K1.** TA kiểm trên bản khôi phục Task 31, Job 35, loại 4 hộp E6 và xuất [snapshot K1](snapshots/r1_L4_K1.csv) với 99 hộp. Ca `s05f09`, ID gốc TD `9968`, giữ chiều dài 2,86 m trong K1. Ở K2, TB kiểm Top/Side để xác định cụm điểm phía sau thuộc cùng xe hay vật khác trước khi sửa chiều dài. Nếu vẫn thiếu bằng chứng, chuyển Coach phân xử.

**L3 · K2 vòng 1.** TA khôi phục backup K1 của TD trên Task 32, Job 36, đối chiếu đủ 161 hộp theo hình học và xuất [K2 L3](snapshots/r1_L3_K2.csv) với 78 hộp trên sáu frame. Có 75 hộp giữ nguyên ID local và hình học, 3 hộp Cyclist ở `s01f37` giữ nguyên hình học nhưng được cấp ID mới, 83 hộp không còn trong K2. [Audit vòng 1](audit_log_r1.csv) ghi 55 hộp E6 đã xác minh. Bàn giao L3 sang vòng 2 còn chờ kiểm lại 28 hộp, ưu tiên `s04f04` (hộp 5301, 5307, 5315 có xe trong ảnh chiếu) và `s04f54` (hộp 5335 chiếu lên người đứng, 5337 chiếu lên người đi xe hai bánh). Cần xác định cụm LiDAR và hộp bao đúng trước khi chốt.

**Ghi khi chốt v1:** mã đề xuất được duyệt, thay đổi lịch/phạm vi, tên bốn snapshot K2 và mốc commit trước QC5. [Lệnh thực hành](../ngay-24/lab-24.md)

## Bàn giao của TA · Vòng 2

| Lượt | Task / Job trên máy TA | Snapshot | QC sau khi xuất |
| --- | --- | --- | --- |
| L1 tác giả → TC | 35 / 39 | [r2_L1_T.csv](snapshots/r2_L1_T.csv) | 75 hộp, 10 cờ R_BUI |
| L3 K1 → TD | 36 / 40 | [r2_L3_K1.csv](snapshots/r2_L3_K1.csv) | 69 hộp, 6 cờ, đã xử lý 9 E6 |
| L4 K2 → TD (QC5) | 37 / 41 | [r2_L4_K2.csv](snapshots/r2_L4_K2.csv) | 62 hộp, 0 cờ, đã sửa 2 E8 |

**L1.** Giữ 10 hộp gắn cờ E6 sau khi rà ảnh chiếu. Xe ở s04f24 có hình rõ trên hai camera. Ở s05f24 ảnh chiếu trùng khu vực có xe hai bánh và LiDAR còn cụm điểm tại hộp. Chuyển TC kiểm lại các cụm thưa hoặc bị che, ưu tiên ID 4295 ở s02f55, 4305 ở s03f23 và 4355 ở s05f24.

**L3.** Bỏ 9 hộp E6 đã xác minh từ camera và LiDAR, gồm ID đầu vào 5657 và 5673. Giữ sáu cờ để TD kiểm nối. ID đầu ra 4367, 4373, 4375 ở s01f37 nằm gần cụm xe hai bánh và cây nên cần tách vật theo Top/Side. ID 4382 và 4400 có xe trong ảnh chiếu nhưng điểm thưa. ID 4414 chiếu lên đầu SUV trắng, còn cờ R_PTS do không có điểm trong hộp. Đối chiếu thêm camera và vị trí cụm điểm trước khi đổi nhãn.

**L4.** Tái tạo đầu vào từ snapshot K1 của TB và dữ liệu frame trong ZIP L4 có sẵn. Bật occluded cho ID K1 4054 và 4083 theo ảnh camera. Xác minh ZIP cuối của cả ba lượt bằng đối chiếu hình học, lớp và occluded với CSV xuất từ CVAT. Các ZIP giữ trong thư mục local để chuyền riêng.
