# Phiếu tự kiểm cá nhân · Day 24

- **Họ và tên:** Tạ Đức Thắng
- **Mã sinh viên:** 2A202603163

Đọc [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html). Tự trả lời rồi mới mở gợi ý. Có thể ghi trên giấy hoặc lưu phiếu PDF trực tiếp từ bài bằng ảnh.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Sai hướng ngược đầu (`E1`, lỗi nặng khi lệch `> 90°`); giữ tâm/kích thước nếu đã khớp và xoay lại mũi tên chỉ về đầu xe. | Trong `bai-xe.jpg`, xe SUV đen lộ cụm đèn hậu đỏ và biển số sau hướng ra lối đi bên phải, đầu xe hướng sang trái sau xe van xanh. Ở sơ đồ `huong-hop.png`, hộp sai có mũi tên chỉ về phía đèn hậu. | Kiểm tra góc nhìn Top trên CVAT, kéo chấm xanh phía ngoài hộp xoay mũi tên về đầu xe rồi đối chiếu lại ảnh camera. |
| Sơ đồ · Đáy hộp | Hộp lơ lửng cao hơn mặt đường (`E2`, lỗi chính); phải hạ cả hộp chứ không kéo riêng cạnh đáy. | Trong `day-hop.png`, hộp sai giữ nguyên chiều cao nhưng nhấc lên tạo khe hở rõ dưới đáy, cắt ngang qua bánh xe; trong `bai-xe.jpg`, lốp xe đen chạm trực tiếp mặt đường gạch. | Trên CVAT ở góc nhìn Side, nhấn giữ trong lòng hộp (tránh chấm đỏ ở góc để không đổi chiều cao `h`) kéo thẳng xuống chạm hàng điểm nền. |
| Sơ đồ · Kích thước và tâm | Khung giữa quá nhỏ (`E3`) cần nới cạnh; khung phải lệch tâm (`E7`) cần giữ kích thước và dời cả hộp. | Trong `kich-thuoc-va-tam.png`, khung giữa đúng tâm nhưng co nhỏ cắt vào hai đầu xe; khung phải đủ kích thước nhưng tâm dịch lên trên và sang phải. Trong `bai-xe.jpg`, đầu xe đen bị xe van xanh che một phần. | Dùng góc nhìn Front/Top để nới cạnh thiếu (nếu `E3`) hoặc dời nguyên hộp về tâm vật (nếu `E7`); kiểm thêm cụm điểm LiDAR và góc nhìn khác cho phần thân xe bị che. |
| Ảnh Hội An | Gán nhãn **người đi bộ (`Pedestrian`)** cho người áo tím đang dắt xe đạp. | Trong `hoi-an.jpg`, người áo tím đứng bên cạnh xe đạp chở hàng, tay giữ tay lái nhưng hai chân (mang dép đỏ) đặt trên mặt đường, không ngồi trên yên điều khiển xe (`Cyclist` chỉ áp dụng khi ngồi lái). | Nếu gặp góc ảnh bị che chân hoặc yên xe, cần xem thêm góc camera từ phía sau/bên thấp hoặc cụm điểm LiDAR; khi vẫn thiếu bằng chứng thì ghi **chờ kiểm thêm**. |
| Lô A | **Giao lô (`Release`)** | Đã kiểm đủ `60` hộp và đủ hạn ngạch, lỗi chính `3/60 = 5%` (đạt ngưỡng `≤ 5%`), không có lỗi nặng, đã quét đủ frame, không có `E5` và không còn ca chờ phân xử. | Ký xác nhận bàn giao lô (vẫn lưu ý cỡ mẫu `60` có khoảng tin cậy Wilson 95% khá rộng từ `1,7%–13,7%`, nên cần duy trì kiểm soát ở các lô sau). |
| Lô B | **Sửa và kiểm lại (`Rework`)** | Tuy mẫu `60` hộp có `3` lỗi chính (`5%`) và chưa thấy lỗi nặng trong mẫu, lượt quét frame xác minh `1` người ở `22 m` chưa có hộp (`E5`). Vì `22 m ≤ 30 m`, đây là lỗi `E5` mức nặng. | Trả lô để bổ sung nhãn cho người ở `22 m`, rà soát lại các frame còn lại tránh sót vật cự ly gần `≤ 30 m` rồi chạy lại kiểm tra trước khi giao. |
| Lô C | **Chờ kiểm (`Hold`)** | Mẫu `60` hộp đạt `3/60` lỗi chính và chưa có căn cứ `Rework` khác, nhưng đang có `1` vật nghi bỏ sót chưa đủ ảnh xác minh thuộc phạm vi gán nhãn hay không. | Ghi mã frame và vị trí nghi thiếu vào danh sách chờ phân xử; lấy thêm góc camera khác hoặc kiểm tra cụm điểm LiDAR để xác nhận vật có nằm trong `≤ 50 m` và đủ điều kiện gán không. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:
- Ban đầu dễ nhầm giữa kéo cạnh đáy khi hộp lơ lửng (`E2`) với việc hạ cả hộp — sau khi đối chiếu thấy kéo cạnh đáy làm sai chiều cao `h`, nên luôn phải kéo cả lòng hộp; ngoài ra với ca nghi bỏ sót ở Lô C, cần kiểm chứng cự ly (`≤ 30 m` là `E5` nặng dẫn tới `Rework`, còn `> 30–50 m` là `E5` chính) bằng cả camera lẫn LiDAR thay vì kết luận vội khi thiếu góc nhìn.

