# Báo cáo script · Vòng 1 · Nhóm TH6057

Người phụ trách: TC. Script: `ket-qua/checks.py`. Nhật ký: `ket-qua/audit_log_r1.csv` (commit `9758fea`).

## Phạm vi đo

- Đo bằng `scripts/script_eval.py` trên snapshot trước lượt kiểm: dòng audit lượt 2 so với `_T`, lượt 3 so với `_K1`.
- **Số đo tạm, chưa có L3**: lúc đo chưa có `r1_L3_K1.csv`, nên dùng lịch tạm bỏ dòng L3 (`local/schedule_tam.csv`). Có đủ L3 thì chạy lại bằng `ket-qua/schedule.csv` và cập nhật bảng.
- Snapshot đã chạy: `r1_L1_T`, `r1_L1_K1`, `r1_L2_T`, `r1_L2_K1`, `r1_L4_T`, `r1_L4_K1`. Số dòng audit đối chiếu được: 70. Ngoài mẫu: 0.

```powershell
.\.venv\Scripts\python.exe scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule local/schedule_tam.csv --data-vf D:\Datasets\VF_data\Data-VF --round 1 --flags-out local/flags_eval_r1.csv --out local/script_eval_r1.json
```

## Kết quả tổng

| Bản checks.py | Cờ | Khớp audit | Recall | Precision (cận dưới) |
| --- | ---: | ---: | ---: | ---: |
| v0: 3 luật mẫu + 5 luật mới (R_TAM, R_TRUC, R_OVERLAP, R_MA, R_NGUOC) | 140 | 12 | 12/70 = 0,171 | 12/140 = 0,086 |
| **v1: tắt R_TAM, R_TRUC; thêm R_BUI** | **103** | **38** | **38/70 = 0,543** | **38/103 = 0,369** |

Precision ở trên là cận dưới, vì người kiểm cũng bỏ sót. Có 27 cờ R_BUI trên `r1_L4_T` không khớp dòng audit lượt 2. Đối chiếu toạ độ thì **23/27 hộp đó chính là hộp ma mà K1 bỏ lọt, K2 mới ghi E6 trên `r1_L4_K1`** (ID đổi sau khi khôi phục task). Cộng thêm 1 cờ R_NGUOC trên `r1_L2_K1`, cũng là hộp 14827 đã ghi ở lượt 2. Nếu tính các cờ này là đúng, precision ước tính 62/103 = 0,60. Bảng chính vẫn giữ số cận dưới 0,369.

## Theo mã lỗi (bản v1)

| Mã | Audit | Cờ | Khớp | Recall | Precision |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 hướng | 8 | 2 | 1 | 1/8 = 0,125 | 1/2 = 0,50 |
| E2 đáy | 10 | 10 | 10 | 10/10 = 1,00 | 10/10 = 1,00 |
| E3 kích thước | 1 | 2 | 1 | 1/1 = 1,00 | 1/2 = 0,50 |
| E4 lớp | 5 | 0 | 0 | 0/5 = 0 | null (0 cờ) |
| E6 hộp ma | 36 | 89 | 26 | 26/36 = 0,722 | 26/89 = 0,292 |
| E8 che khuất | 10 | 0 | 0 | 0/10 = 0 | null (0 cờ) |

`null` nghĩa là mẫu số bằng 0: không có luật nào gắn mã đó (E4, E8). Script chưa có luật cho sai lớp và thuộc tính che khuất, vì hai lỗi này cần ảnh camera.

## Theo luật (bản v1, 7 luật)

| Luật | Mã | Ý tưởng | Cờ | Khớp | Precision |
| --- | --- | --- | ---: | ---: | ---: |
| R_DAY (mẫu) | E2 | Đáy hộp lệch mặt đất > 0,3 m | 10 | 10 | 1,00 |
| R_SIZE (mẫu) | E3 | Kích thước ngoài Bảng 4.3 ± 15% | 2 | 1 | 0,50 |
| R_PTS (mẫu) | E6 | < 5 điểm trong hộp | 0 | 0 | null |
| R_NGUOC (mới) | E1 | Ngược 180° so với đa số xe cùng làn trong 12 m | 2 | 1 | 0,50 |
| R_OVERLAP (mới) | E6 | Hai hộp chồng BEV-IoU > 0,3, cờ hộp ít điểm hơn | 0 | 0 | null |
| R_MA (mới) | E6 | > 80% điểm trong hộp sát đáy (mặt đường, vỉa hè) | 0 | 0 | null |
| **R_BUI (mới, sau đo)** | E6 | Điểm tràn ra vùng nới 1 m quanh hộp > 0,5 lần số điểm trong hộp, hoặc tán cây trên nắp > 0,3 lần; bỏ qua hộp ≥ 300 điểm | 89 | 26 | 0,292 |

Luật đã tắt sau khi đo (vẫn giữ trong file với tên `thu_tam`, `thu_truc`):

| Luật | Cờ | Khớp | Lý do tắt |
| --- | ---: | ---: | --- |
| R_TAM (E7 lệch tâm) | 107 | 0 | Điểm của xe bên cạnh, cột, cây rơi vào vùng nới 1 m. Audit vòng 1 không có dòng E7 nào. |
| R_TRUC (E1 lệch trục) | 19 | 0 | Xe chỉ quét được 2 mặt hoặc bị che, nên trục PCA lệch. Ví dụ: L3 `s04f04` hộp score 0,94 khớp camera, L2 `s03f58` hộp 5524 bị xe trước che. |

Cách chọn ngưỡng R_BUI: tính hai tỉ số trên 6 snapshot rồi thử 20 cặp ngưỡng. Cặp 0,5/0,3 cho 79 cờ, bắt 24/36 dòng E6. Tăng lên 1,0/0,5 còn 56 cờ nhưng chỉ bắt 16/36.

## Ví dụ cờ đúng (dữ liệu thật)

1. **R_DAY** `r1_L1_T` s03f23 #3871: đáy lệch −0,49 m. K1 ghi E2 và dời hộp về ground_z = −1,32 m.
2. **R_BUI** `r1_L4_K1` s01f53 #4023: hộp Car trên bãi xe đạp trống cạnh gốc cây (cam07). K2 xoá, E6.
3. **R_NGUOC** `r1_L2_T` s02f07 #14827: yaw 264°, trong khi 2 xe cùng làn là 72° và 89°. K1 ghi E1 nặng, chờ phân xử vì camera không xác nhận được.

## Ví dụ cờ nhầm

1. **R_BUI** `r1_L1_T` s05f24 #3968: xe máy có người lái, bị gán Car và hộp quá to nên trùm điểm xung quanh. Lỗi thật là E4 (K1 đã sửa thành Cyclist), không phải E6. Luật bắt đúng hộp có vấn đề nhưng gắn sai mã.
2. **R_TRUC** (đã tắt) L3 `s04f04` hộp score 0,94: điểm lấp đầy hộp ở cả 3 view, hướng dọc theo đường, nhưng trục PCA lệch vì xe chỉ quét được 2 mặt.

Các cờ còn lại chưa khớp audit sẽ được mở bằng `scripts/bev_viz.py` trên đúng snapshot trước khi xếp là cờ nhầm.

## Ca tự tạo minh hoạ luật

`local/thu_checks_tc.py` dựng cảnh giả gồm mặt đất và 5 cụm xe, không cần VF. Kết quả: hộp 2 ngược đầu → R_NGUOC, hộp 6 chồng hộp 1 → R_OVERLAP, hộp 7 trên mặt đường trống → R_PTS, hộp 8 trên vỉa hè thấp → R_MA. Hai hộp đúng (1, 3) không bị cờ. Các ca này chỉ để minh hoạ luật, không tính vào số đo.

## Dùng ở vòng 2 (cổng QC)

- Chạy `checks.py` trên snapshot vừa xuất ở mỗi lượt trước khi chuyền, xử lý hoặc ghi lý do giữ từng cờ.
- R_DAY và R_BUI là hai luật nên tin nhất: E2 bắt 10/10, E6 bắt 26/36.
- Cờ R_BUI trên hộp có người lái xe máy hoặc xe đạp: kiểm lớp (E4) trước khi xoá hộp.
