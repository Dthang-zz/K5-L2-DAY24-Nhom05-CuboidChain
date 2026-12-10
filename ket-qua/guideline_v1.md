# Guideline gán nhãn Cuboid 3D · v1 (Nhóm 05 · K5-L2)

- **Phạm vi & hệ trục:** Giữ nguyên phạm vi lưu trữ `≤ 50 m` (`127` hộp trọng tâm `≤ 30 m` + vùng `30–50 m`) để phục vụ lấy mẫu QC 5 và đối chiếu Gold. Theo Đơn A (`ĐX-04`), dải trọng tâm **`≤ 30 m`** được siết chuẩn sai số kiểm tự động. Dùng chế độ cuboid **Shape**, 5 lớp cố định: `Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`.

## Quy tắc áp dụng Vòng 2 (cập nhật theo các ĐX đã duyệt)

| Rule ID | Chủ đề | Tiêu chí đo được (v1) | Mã ĐX áp dụng |
| :--- | :--- | :--- | :--- |
| `[R-N05-01]` | Che khuất (`occluded`) | Bật `occluded = 1` khi vật bị che khuất từ `15–20%` trở lên; tách riêng thao tác chỉnh `occluded` khỏi chỉnh `yaw`. | *(giữ v0)* |
| `[R-N05-02]` | Thưa điểm, hộp ma & đối chiếu camera | Hộp tạo mới bắt buộc xác nhận cụm điểm thật trên `≥ 2` góc camera (cấm tạo từ tán cây, hàng rào, bó vỉa, cột đèn). Mọi lượt trước khi chuyền phải qua cổng `R_HANG_RAO_CAY`, `R_RONG_TAM`, `R_PTS`. | `ĐX-03` |
| `[R-N05-03]` | Hướng đầu xe (`yaw`) | Đối chiếu đèn pha/đuôi trên camera và trục làn qua cổng `R_HUONG_XE` trước khi bàn giao lượt; xe quay ngược `> 90°` trên cùng dải đường là `E1` nặng. | `ĐX-03` |
| `[R-N05-04]` | Đáy chạm mặt đường (`z`) | Đáy `(z - h/2)` cách mặt đường cục bộ `≤ 0.30 m` (mục tiêu kiểm chỉnh `|dz| ≤ 0.20 m`). Khi chỉnh `l/w` bắt buộc kiểm lại Side view và chạy cổng `R_DAY`. | `ĐX-02` |
| `[R-N05-05]` | Ranh giới lớp | Giữ nguyên quy ước `1` hộp gộp `Cyclist` (người + xe hai bánh), phân tách rõ `Pedestrian` và `Car`/`Truck`/`Bus`. | *(giữ v0; `ĐX-05` bị từ chối)* |
| `[R-N05-06]` | Kích thước chuẩn & Đơn A | Toàn bộ hộp `Car`/`Truck`/`Bus` phải đạt chuẩn Bảng 4.3 gốc qua `R_KHUNG_CHUAN` (`Car`: `3.8–5.3 × 1.7–2.1 × 1.4–2.1 m`). Trong vùng **`≤ 30 m`**, sai số kích thước qua `R_SIZE` siết còn **`±5%`** (`Car`/`Truck`/`Bus`) và **`±10%`** (`Cyclist`/`Pedestrian`); vùng `30–50 m` giữ `±15%`. Tâm lệch `≤ 0.30 m`. | `ĐX-01`, `ĐX-04` |

## Changelog v0 → v1

| Phiên bản | Mã đề xuất | Thay đổi đã áp dụng | Lý do / Bằng chứng |
| :--- | :--- | :--- | :--- |
| `v1` | `ĐX-01` | Siết `Car` đạt chuẩn Bảng 4.3 gốc (`l ≥ 3.80 m, w ≥ 1.70 m, h ≥ 1.40 m`) qua cổng `R_KHUNG_CHUAN` thay vì bỏ qua trong khoảng ±15%. | `E3` chiếm `27/82` (`32.9%`) lỗi Vòng 1; bản `K2` còn `10` xe `w = 1.66–1.699 m`. |
| `v1` | `ĐX-02` | Bắt buộc kiểm cổng `R_DAY` + view Side sau mỗi lần chỉnh `l/w`, mục tiêu siết `|dz| ≤ 0.20 m`. | `E2` chiếm `17/82` (`20.7%`) lỗi Vòng 1; còn `16` hộp bản `K2` có `|dz| = 0.21–0.29 m`. |
| `v1` | `ĐX-03` | Bắt buộc kiểm cổng `R_HUONG_XE` & `R_HANG_RAO_CAY` trước khi chuyền lượt; hộp mới phải xác nhận qua `≥ 2` góc camera. | Tránh `14` ca `E6` (`17.1%`) và bắt dứt điểm `3` xe ngược đầu sót ở Vòng 1 (`#9555`, `#9681`, `#9745`). |
| `v1` | `ĐX-04` *(Đơn A)* | Trong vùng `≤ 30 m`, siết `R_SIZE` từ `±15%` xuống **`±5%`** (`Car`/`Truck`/`Bus`) và **`±10%`** (`Cyclist`/`Pedestrian`); giữ nguyên xe thật vùng `30–50 m`. | Áp dụng Đơn A phút 145 trên `127` hộp `≤ 30 m` mà vẫn bảo toàn `78` hộp `30–50 m` cho QC5 & Gold. |
| *(Không áp dụng)* | `ĐX-05` *(tu_choi)* | Đề xuất tách `Cyclist` thành 2 hộp rời bị từ chối — giữ nguyên `[R-N05-05]` v0. | Tuân thủ quy trình không thay đổi quy tắc khi đề xuất chưa được duyệt. |
