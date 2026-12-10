# Báo cáo script · Nhóm XYZ (TH6057)

TC phụ trách 7 luật trong `checks.py`. Số đo dùng hai snapshot trước lượt kiểm cho mỗi phần việc. Audit lượt 2 đối chiếu với bản tác giả T, audit lượt 3 đối chiếu với K1. Mỗi vòng chạy đủ 8 snapshot của L1–L4.

## Kết quả theo vòng

| Vòng | Audit đối chiếu | Audit ngoài mẫu | Cờ duy nhất | Khớp | Recall | Precision cận dưới |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 157 | 0 | 359 | 87 | 87/157 = 55,4% | 87/359 = 24,2% |
| 2 | 16 | 0 | 59 | 13 | 13/16 = 81,2% | 13/59 = 22,0% |

Cờ được gộp theo snapshot, frame, hộp và mã lỗi trong bảng tổng. Bảng theo luật có thể đếm cùng một hộp ở nhiều luật. Precision là cận dưới vì các cờ ngoài audit vẫn cần đối chiếu camera và LiDAR.

## Kết quả theo mã lỗi

| Vòng | Mã | Audit | Cờ | Khớp | Recall | Precision cận dưới |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | E1 | 9 | 2 | 2 | 2/9 = 22,2% | 2/2 = 100,0% |
| 1 | E2 | 10 | 133 | 10 | 10/10 = 100,0% | 10/133 = 7,5% |
| 1 | E3 | 1 | 2 | 1 | 1/1 = 100,0% | 1/2 = 50,0% |
| 1 | E4 | 6 | 0 | 0 | 0/6 = 0,0% | — |
| 1 | E6 | 111 | 222 | 74 | 74/111 = 66,7% | 74/222 = 33,3% |
| 1 | E8 | 20 | 0 | 0 | 0/20 = 0,0% | — |
| 2 | E6 | 14 | 59 | 13 | 13/14 = 92,9% | 13/59 = 22,0% |
| 2 | E8 | 2 | 0 | 0 | 0/2 = 0,0% | — |

## Kết quả theo luật

| Luật | Cờ V1 | Khớp V1 | Cờ V2 | Khớp V2 |
| --- | ---: | ---: | ---: | ---: |
| R_DAY | 133 | 10 | 0 | 0 |
| R_SIZE | 2 | 1 | 0 | 0 |
| R_PTS | 8 | 2 | 2 | 0 |
| R_NGUOC | 2 | 2 | 0 | 0 |
| R_OVERLAP | 0 | 0 | 0 | 0 |
| R_MA | 1 | 1 | 2 | 2 |
| R_BUI | 216 | 74 | 57 | 13 |

Vòng 1, R_DAY bắt 10/10 lỗi đáy đã ghi và R_BUI khớp 74 dòng audit. Vòng 2, các luật E6 bắt 13/14 lỗi hộp ma. Hai lỗi E8 được xác nhận bằng ảnh camera.

## Tái lập số đo

```powershell
python -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf D:/Datasets/VF_data/Data-VF --round 1
python -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf D:/Datasets/VF_data/Data-VF --round 2
```

## Ví dụ rà cờ từ sprint

1. **R_DAY** `r1_L1_T` s03f23 #3871: đáy lệch −0,49 m. K1 ghi E2 và dời hộp về ground_z = −1,32 m.
2. **R_BUI** `r1_L4_K1` s01f53 #4023: hộp Car trên bãi xe đạp trống cạnh gốc cây (cam07). K2 xoá, E6.
3. **R_NGUOC** `r1_L2_T` s02f07 #14827: yaw 264°, trong khi 2 xe cùng làn là 72° và 89°. K1 ghi E1 nặng, chờ phân xử vì camera không xác nhận được.

## Ví dụ cờ nhầm

1. **R_BUI** `r1_L1_T` s05f24 #3968: xe máy có người lái, bị gán Car và hộp quá to nên trùm điểm xung quanh. Lỗi thật là E4 (K1 đã sửa thành Cyclist), không phải E6. Luật bắt đúng hộp có vấn đề nhưng gắn sai mã.
2. **R_TRUC** (đã tắt) L3 `s04f04` hộp score 0,94: điểm lấp đầy hộp ở cả 3 view, hướng dọc theo đường, nhưng trục PCA lệch vì xe chỉ quét được 2 mặt.

Các cờ còn lại chưa khớp audit sẽ được mở bằng `scripts/bev_viz.py` trên đúng snapshot trước khi xếp là cờ nhầm.

## Ca tự tạo minh hoạ luật

`local/thu_checks_tc.py` dựng cảnh giả gồm mặt đất và 5 cụm xe, không cần VF. Kết quả: hộp 2 ngược đầu → R_NGUOC, hộp 6 chồng hộp 1 → R_OVERLAP, hộp 7 trên mặt đường trống → R_PTS, hộp 8 trên vỉa hè thấp → R_MA. Hai hộp đúng (1, 3) không bị cờ. Các ca này chỉ để minh hoạ luật, không tính vào số đo.
