# L4 · TD · Tác giả vòng 2

- Đầu vào: `snapshots/r1_L4_K2.csv` (67 cuboid).
- Đầu ra: `snapshots/r2_L4_T.csv`.
- Cổng `checks.py` chạy đủ 7 luật và trả 4 cờ E6 (`R_BUI`) trên 67 cuboid. Cả bốn hộp `4095`, `4096`, `4107` và `4108` nằm ở `s05f29`.
- Kết quả 0 cờ trước đó bỏ sót `R_BUI` vì điểm gọi `main()` đứng trước định nghĩa luật. Đã sửa thứ tự và chạy lại.

Bản CSV giữ dữ liệu từ K2 vòng 1. TD chuyển bốn cờ cho TB đối chiếu camera và LiDAR trước khi sửa hoặc xóa hộp. Từng cờ vẫn chờ xác minh, nên nhật ký vòng 2 chưa có lỗi xác nhận cho lượt TD.

TB đã thực hiện lượt K2 vòng 1. Dùng CVAT task hoặc backup từ chính lượt đó, đối chiếu với `r2_L4_T.csv` rồi kiểm K1 và xuất `r2_L4_K1.csv`. Sau đó TA kiểm K2 và xuất `r2_L4_K2.csv`.
