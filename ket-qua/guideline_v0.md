# Guideline gán nhãn Cuboid 3D · v0 (Nhóm 05 · K5-L2)

- **Phạm vi & hệ trục:** Kiểm mọi vật thuộc 5 lớp trong bán kính ngang `≤ 50 m` tính theo tâm hộp. Trục `x` sang trái, `y` ra sau, `z` hướng lên; `yaw` tính từ `+x` ngược chiều kim đồng hồ (radian). Dùng chế độ cuboid **Shape** cho từng frame (không dùng Track).
- **Năm lớp cố định:** `Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`.

## Quy tắc đo được (Rule ID)

| Rule ID | Chủ đề | Tiêu chí đo được |
| :--- | :--- | :--- |
| `[R-N05-01]` | Che khuất (`occluded`) | Bật `occluded = 1` khi vật bị che khuất từ `15–20%` diện tích/thân vật trở lên so với quan sát camera + LiDAR; dưới ngưỡng đặt `occluded = 0`. |
| `[R-N05-02]` | Thưa điểm & phạm vi | Trong `≤ 50 m`, vật có từ `≥ 5` điểm LiDAR hoặc nhìn thấy rõ trên ảnh camera phải được gắn hộp (bỏ sót ở `≤ 30 m` là lỗi nặng). Hộp có `< 5` điểm mà không thấy vật tương ứng trên camera được coi là hộp ma (`E6`) và phải xóa. |
| `[R-N05-03]` | Hướng đầu xe (`yaw`) | Mũi tên hướng `+x` của hộp phải chỉ về phía đầu vật thể (đối chiếu đèn pha/đèn hậu trên camera và hướng di chuyển). Lệch `30°–90°` là sai hướng (`E1` mức `chinh`); lệch `> 90°` là ngược đầu (`E1` mức `nang`). |
| `[R-N05-04]` | Đáy chạm mặt đường (`z`) | Đáy hộp (`z - h/2`) phải chạm hàng điểm mặt đường cục bộ ở góc nhìn Side; độ hở hoặc chìm so với mặt đường `≤ 0.30 m`. Khi sửa chỉ dời cả hộp lên/xuống để giữ nguyên chiều cao `h`. |
| `[R-N05-05]` | Ranh giới lớp (`Car`/`Truck`, `Pedestrian`/`Cyclist`) | Xe con, hatchback, SUV, sedan gán `Car`; xe tải có thùng chở hàng tách biệt/xe van cỡ lớn vượt khung `Car` gán `Truck`; xe buýt chở khách gán `Bus`. Người đang ngồi điều khiển xe hai bánh gán `Cyclist`; người đi bộ hoặc dắt xe (chân đặt trên mặt đường) gán `Pedestrian`. |
| `[R-N05-06]` | Kích thước & tâm hộp | Kích thước `(l, w, h)` phải khớp cụm điểm vật thể với sai số `≤ 15%` và nằm trong dải Bảng 4.3 (±15%): `Car` (`3.8–5.3 × 1.7–2.1 × 1.4–2.1 m`), `Truck` (`2.0–16.0 × 1.5–2.6 × 0.8–4.1 m`), `Bus` (`10.0–18.5 × 2.5–3.1 × 3.0–3.5 m`), `Cyclist` (`1.6–3.5 × 0.5–1.5 × 1.4–2.0 m`), `Pedestrian` (`0.3–0.9 × 0.3–0.9 × 0.9–1.95 m`). Tâm hộp lệch `≤ 0.30 m` (`BEV-IoU ≥ 0.70` so với vật thật). |

## Bảng mã lỗi áp dụng (E1–E8)

| Mã | Tên lỗi | Cách nhận biết | Mức mặc định |
| :--- | :--- | :--- | :--- |
| `E1` | Sai hướng | Yaw lệch `> 90°` (ngược đầu) = `nang`; lệch `30°–90°` = `chinh`. | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Đáy hộp lơ lửng hoặc chìm `> 0.30 m` so với mặt đường. | `chinh` |
| `E3` | Sai kích thước | Dài, rộng hoặc cao lệch `> 15%` hoặc ngoài dải Bảng 4.3 (±15%). | `chinh` |
| `E4` | Sai lớp | Nhầm `Car`/`Truck`, `Bus`/`Truck` (`chinh`); nhầm `Pedestrian`/`Cyclist` (`nang`). | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật đủ điểm hoặc rõ trên camera trong `≤ 50 m` chưa có hộp (`≤ 30 m`: `nang`, `> 30–50 m`: `chinh`). | `nang` / `chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (ít điểm `< 5`, trùng mặt đất, tường, cây hoặc trùng hộp khác). | `chinh` |
| `E7` | Lệch tâm | Tâm hộp lệch rõ khỏi cụm điểm (`> 0.30 m`; khi so Gold: `0.50 ≤ BEV-IoU < 0.70`). | `chinh` |
| `E8` | Sai thuộc tính che khuất | `occluded` bật/tắt sai so với ngưỡng `15–20%`. | `nhe` |
