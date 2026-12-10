# Báo cáo đối chiếu Gold · Nhóm TH6057

- **Bộ snapshot v1 khóa trước QC 5 và dùng để so Gold:** `r2_L1_K2.csv`, `r2_L2_K2.csv`, `r2_L3_K2.csv`, `r2_L4_K2.csv` (commit `1a083fa`, tổng **255 cuboid** trên 24 frame: {'Car': 208, 'Cyclist': 33, 'Pedestrian': 7, 'Truck': 2, 'Bus': 5}).
- **Trạng thái đối chiếu Gold của Coach:** Chờ Coach công bố bảng điểm Gold cho bộ frame thực hành (`SEED 1159814286`). Không lưu dữ liệu Gold trong fork Public theo quy định.

## 1. Bảng kết quả đối chiếu Gold (chờ Coach công bố)

| Chỉ tiêu Gold | Giá trị | Ghi chú |
| --- | --- | --- |
| F1 theo lớp (`Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`) | Chờ Coach chiếu | Cập nhật ngay khi Coach mở bảng |
| F1 trung bình có trọng số theo số hộp Gold | Chờ Coach chiếu | Mốc thang điểm: 0 ở ≤ 0,50 → 15 ở ≥ 0,85 |
| Số ca ngược đầu (> 90°) | Chờ Coach chiếu | Nhóm đã tự rà soát và xử lý 100% ca E1 nặng qua 2 vòng |
| Sai số đáy trung bình (m) & kích thước trung bình (%) | Chờ Coach chiếu | Cổng QC `R_DAY` đạt 0 cờ trên cả 4 phần việc v1 |

## 2. Thống kê chuyển đổi pre-label (`r0` → `v1`) toàn nhóm

| Phần việc | Pre-label `r0` | Cuối `v1` | Giữ nguyên | Sửa | Xóa (E6) | Thêm (E5) | Chi phí sửa |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 (TA) | 198 | 75 | 57 | 14 | 127 | 4 | 49.1 |
| L2 (TB) | 229 | 50 | 27 | 18 | 184 | 5 | 69.2 |
| L3 (TC) | 182 | 68 | 59 | 8 | 115 | 1 | 39.5 |
| L4 (TD) | 203 | 62 | 47 | 13 | 143 | 2 | 51.4 |
| **Tổng** | **812** | **255** | **190** | **53** | **569** | **12** | **209.2** |

## 3. Ba nhận xét có số về chất lượng v1 và tác động của dây chuyền

1. **Hộp ma từ PointPillars mặc định chiếm tỷ lệ rất lớn:** Toàn nhóm đã xóa **569/812 hộp (`70.1%`)** là hộp ma trên thân cây, bụi cây, hàng rào và xe ego (`d < 2 m`). Chi phí sửa tổng `209.2` lớn hơn vẽ từ đầu (`255`), cho thấy cần nâng ngưỡng score và thêm lọc bụi cây ngay ở bước pre-label.
2. **Tác động rõ rệt của hai lượt kiểm chéo và cổng QC:** Lượt kiểm K1/K2 Vòng 1 phát hiện 157 dòng lỗi (nhiều nhất là E6 hộp ma, E2 đáy lệch và E1 ngược đầu), trong đó riêng K1 TB bắt 28 lỗi ở L1 (4 E1 nặng, 10 E2, 4 E4, 10 E8) và K2 TB bắt 37 lỗi ở L4 (32 E6, 3 E1 nặng, 1 E3, 1 E4). Sang Vòng 2 có cổng QC `checks.py`, tổng dòng audit giảm **89,8%** (từ 157 xuống 16).
3. **Ca pre-label dễ lọt qua các lượt kiểm:** Hộp `#14827` (`s02f07`, L2) từ pre-label có yaw ngược ~180° nhưng camera `cam08` quá xa không thấy đèn hậu nên bị giữ qua cả 3 lượt Vòng 1; chỉ đến Vòng 2 khi áp dụng đề xuất `CR-TH6057-03` (dùng hướng làn làm bằng chứng phụ) kết hợp cờ `R_NGUOC` mới được xoay lại đúng chiều.
