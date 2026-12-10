# Guideline v1 · Vòng 2 · TH6057

Bản tạm áp dụng quy tắc v0 trong khi chờ Coach duyệt đề xuất. Gán cuboid dạng Shape trong bán kính ngang 50 m theo tâm, với năm lớp Car, Truck, Bus, Cyclist và Pedestrian. Kiểm tâm ở Top, kích thước ở Front và Side, hướng và lớp bằng camera.

## Nhật ký thay đổi

| Đề xuất | Quy tắc | Tình trạng | Áp dụng |
| --- | --- | --- | --- |
| CR-TH6057-01 | R-TH6057-01 · Che khuất | Chờ Coach duyệt | Quy tắc v0 |
| CR-TH6057-02 | R-TH6057-04 · Sai đáy | Chờ Coach duyệt | Quy tắc v0 |
| CR-TH6057-03 | R-TH6057-03 · Hướng đầu | Chờ Coach duyệt | Quy tắc v0 |

Khi Coach duyệt, ghi người duyệt vào biểu mẫu và cập nhật quy tắc cùng mã đề xuất. Nếu một hộp trong mẫu QC vẫn mơ hồ do đề xuất chờ duyệt, ghi `ambiguous_pending=yes`. [Guideline v0](guideline_v0.md) · [Biểu mẫu đề xuất](cr_form.csv)

## Quy tắc đang áp dụng

| Rule ID | Cách kiểm và tiêu chí | Mã lỗi |
| --- | --- | --- |
| `R-TH6057-01` | Bật `occluded` khi camera hoặc LiDAR cho thấy một phần vật bị vật khác che. Căn hộp bao cả phần khuất suy ra được. Ghi vật che và góc nhìn làm bằng chứng. | E8 nhẹ |
| `R-TH6057-02` | Với cụm thưa, khoảng 15–20% thể tích quan sát được là mốc xem xét để gán hộp. Dưới mốc đó, gán khi camera và hình dạng đủ rõ để xác định vật và vị trí. Dưới 5 điểm chỉ là cờ kiểm lại. Nếu chưa đặt được hộp đáng tin cậy, ghi vị trí và chuyển phân xử. | E6 chính khi xác minh hộp ma. E5 nặng ở ≤30 m và chính ở trên 30–50 m khi xác minh vật đủ điều kiện bị thiếu |
| `R-TH6057-03` | Ở Top, đối chiếu mũi tên cuboid với đầu xe qua camera. Dùng góc lệch nhỏ nhất theo vòng tròn. Chấp nhận đến 30°, lệch trên 30° đến 90° ghi E1 chính, trên 90° ghi E1 nặng. | E1 |
| `R-TH6057-04` | Ở Side, đối chiếu `z − h/2` với mặt đường ngay dưới vật. Sai số tuyệt đối trên 0,30 m ghi E2. Khi đáy sai mà chiều cao đúng, dời cả hộp. | E2 chính |
| `R-TH6057-05` | Bán tải và van chở hàng là Truck. Van chở người là Car. Dùng ảnh camera để xác nhận thùng hàng, vách ngăn khoang hàng hoặc dãy ghế hành khách. Đối chiếu dài, rộng, cao với Bảng 4.3. Khi chỉ kích thước phù hợp mà công năng vẫn chưa rõ, chuyển phân xử. | E4 chính khi nhầm Car/Truck |
| `R-TH6057-06` | Đối chiếu dài, rộng và cao với cụm điểm và Bảng 4.3. Đánh dấu khi một chiều lệch trên 15% so với vật hoặc ngoài dải của lớp. Kiểm thêm tâm ở Top nếu hộp lệch rõ khỏi cụm điểm, thường trên 0,30 m. | E3 và E7 chính |

Người đang đi xe hai bánh là Cyclist, gán một hộp bao người và xe. Người đang dắt xe là Pedestrian. Nhầm hai lớp này là E4 nặng.

Với ca chờ phân xử, ghi frame, vị trí, Rule ID và điều cần xác minh. [Mã lỗi Day 24](../docs/lab-day24.html#khuon-ma-loi)
