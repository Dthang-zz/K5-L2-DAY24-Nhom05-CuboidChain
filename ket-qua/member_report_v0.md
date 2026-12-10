# Báo cáo điểm yếu v0 · Nhóm 05 (`K5-L2`)

- **Nguồn:** [audit_log_r1.csv](audit_log_r1.csv) (`82` dòng lỗi ở Vòng 1, trong đó `60` lỗi ghi nhận ở lượt 2 và `22` lỗi tìm thấy sau lượt 3) · [audit_report_r1.json](audit_report_r1.json).
- **Lịch chuyền Vòng 1:** [schedule.csv](schedule.csv) (`L1`: `92→89` hộp, `L2`: `65→63` hộp, `L3`: `58→53` hộp; do thực hiện cá nhân, `Thang_1`, `Thang_2`, `Thang_3` đại diện `3` vai tách biệt qua `3` lượt tuần tự).

---

## Bảng 1 · Mã lỗi × tác giả (`nguon_loi = "T"`)

*(Đếm đúng các lỗi do vai tác giả gây ra hoặc bỏ sót theo `audit_report.py`; không gộp `32` lỗi nguyên thủy `nguon_loi = "PL"` chưa được tác giả sửa, trong đó `L1: 14 PL`, `L2: 7 PL`, `L3: 11 PL`.)*

| Tác giả (Phần việc) | Số hộp sau T | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng (`T`) | Mật độ (`lỗi T / 10 hộp`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Thang_1` (`L1`) | 92 | 1 | 4 | 2 | 2 | 4 | 1 | 0 | 4 | **18** | `18/92 = 1.96` |
| `Thang_2` (`L2`) | 65 | 3 | 7 | 0 | 0 | 0 | 0 | 1 | 3 | **14** | `14/65 = 2.15` (`E2`: `1.08`) |
| `Thang_3` (`L3`) | 58 | 2 | 5 | 2 | 0 | 0 | 2 | 0 | 1 | **12** | `12/58 = 2.07` |
| **Cộng toàn nhóm** | **215** | **6** | **16** | **4** | **2** | **4** | **3** | **1** | **8** | **44** | **`44/215 = 2.05`** |

---

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm 1 (`luot = "3"`)

- **Bỏ lọt:** lỗi tồn từ `T` hoặc `PL` (`nguon_loi in {"T", "PL"}`) mà `K1` không sửa, tới lượt `K2` mới bắt (`16` ca).
- **Gây thêm:** lỗi mới do chính `K1` tạo ra khi sửa quá tay hoặc tạo hộp ma (`nguon_loi = "K1"`, `6` ca).

| Người kiểm 1 (Phần việc kiểm V1) | Số hộp kiểm (`K1`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`K1`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Thang_1` (kiểm `L3`) | 56 | 1 | 1 | 2 | 0 | 0 | 3 | 0 | 1 | **8** | **1** (`s02f20 #9739` lệch tâm `E7`) |
| `Thang_2` (kiểm `L1`) | 92 | 0 | 0 | 2 | 0 | 0 | 1 | 0 | 1 | **4** | **4** (`#9557` `E2`, `#9803`/`#9804` `E6`, `#9580` `E7`) |
| `Thang_3` (kiểm `L2`) | 63 | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | **4** | **1** (`s04f15 #9699` lệch yaw `E1`) |
| **Cộng toàn nhóm** | **211** | **2** | **3** | **4** | **0** | **0** | **4** | **1** | **2** | **16** | **6** |

---

## Mỗi người một điểm yếu, một hành động đo được cho Vòng 2

*(Các chỉ số cá nhân đo trên **cùng phần việc tác giả không đổi** `L1/L2/L3` giữa Vòng 1 và Vòng 2 theo công thức cải thiện `7` điểm trong `RUBRIC.md`, chuẩn hóa theo đơn vị `lỗi / 10 hộp` để loại trừ chênh lệch số lượng hộp giữa hai vòng.)*

| Vai / Thành viên | Điểm yếu Vòng 1 (có số) | Hành động đo được ở Vòng 2 | Chỉ số & Mục tiêu Vòng 2 |
| :--- | :--- | :--- | :--- |
| `Thang_1` (`T` ở `L1`; `K1` ở `L3→L2`) | Lỗi `T` ở `L1` đạt `18/92` (`1.96` lỗi / `10` hộp, nổi bật là `4 E2` và `4 E5` ≤ 30 m); khi kiểm `K1` tại `L3` còn bỏ lọt `8/56` hộp (`3 E6`, `2 E3`). | Quét `R_DAY`, `R_HUONG_XE`, `R_KHUNG_CHUAN` bằng `checks.py` trước khi lưu `r2_L1_T`, đồng thời đối chiếu đủ 7 góc camera cho mọi vật trong `≤ 30 m`. | Mật độ lỗi `nguon_loi="T"` của `L1`: từ **`1.96`** → mục tiêu **`≤ 0.50` lỗi / `10` hộp**. |
| `Thang_2` (`T` ở `L2`; `K1` ở `L1→L3`) | Lỗi `E2` chiếm `7/14` (`50.0%`) lỗi `T` tại `L2` (`7/65 = 1.08` lỗi `E2 / 10` hộp); ở vai `K1` tại `L1` gây thêm `4` lỗi (`#9803`, `#9804` từ bó vỉa/cây; `#9557` chìm đáy; `#9580` lệch tâm). | Kiểm tra cao độ đáy qua `R_DAY` + view Side trước khi lưu mọi hộp ở `L2`; khi thêm hộp mới bắt buộc xác nhận cụm điểm khớp ảnh camera ở `≥ 2` góc nhìn. | Mật độ lỗi `E2` (`nguon_loi="T"`) của `L2`: từ **`1.08`** → mục tiêu **`≤ 0.20` lỗi `E2 / 10` hộp**. |
| `Thang_3` (`T` ở `L3`; `K1` ở `L2→L1`) | Tổng lỗi `T` tại `L3` là `12/58` (`2.07` lỗi / `10` hộp, gồm `5 E2`, `2 E1`, `2 E3`, `2 E6`, `1 E8`); tại `K1` của `L2` gây thêm `1` lỗi xoay `yaw +42°` (`#9699`) khi bật `occluded`. | Chạy đầy đủ cổng QC `checks.py` trên `r2_L3_T` trước khi chuyển lượt, tách riêng bước sửa thuộc tính (`occluded`) khỏi thao tác chỉnh góc `yaw`. | Mật độ lỗi `nguon_loi="T"` của `L3`: từ **`2.07`** → mục tiêu **`≤ 0.50` lỗi / `10` hộp**. |

---

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc dự kiến

| Mã lỗi | Số lần Vòng 1 | Quy tắc Vòng 0 liên quan | Mã đề xuất dự kiến (`cr_form.csv`) |
| :--- | ---: | :--- | :--- |
| `E3` (sai kích thước) | `27/82` (`32.9%`) | `[R-N05-06]` (cho phép nới dung sai `±15%`, dẫn tới nhiều xe `Car` bị hụt `< 3.80 m` hoặc hẹp `< 1.70 m` lọt qua kiểm tra). | `ĐX-01` (siết ngưỡng kiểm chuẩn và `R_SIZE` khi chuẩn bị bước sang Vòng 2) |
| `E2` (sai đáy `z`) | `17/82` (`20.7%`) | `[R-N05-04]` (sửa chiều dài `l` trên lưới 3D dễ vô tình kéo chìm/hở đáy `z` và thiếu cảnh báo cho xe xa `30–50 m`). | `ĐX-02` (bắt buộc qua cổng `R_DAY` + giữ nguyên đáy `ground_z` khi chỉnh kích thước) |
| `E6` (hộp ma cây/bụi/hàng rào) & `E1` (ngược đầu) | `14` `E6` + `7` `E1` (`25.6%`) | `[R-N05-02]`, `[R-N05-03]` (nhầm bụi cây/cột đèn thành `Cyclist`/`Truck`/`Bus`, và bỏ sót `3` xe `Car` ngược đầu từ pre-label). | `ĐX-03` (bổ sung đối chiếu camera bắt buộc khi tạo mới hộp & kiểm cổng `R_HUONG_XE`, `R_HANG_RAO_CAY`) |

---

## Lưu ý

- Báo cáo này là phản hồi quy trình dựa trên số liệu để thiết kế hành động cải thiện cho Vòng 2 và xây dựng `cr_form.csv`; **không dùng để xếp hạng thành viên hay vai diễn nào làm tệ nhất**.
- Do `schedule_r2.csv` giữ nguyên `T` (`L1/L2/L3`) và **hoán đổi K1 ↔ K2**, số đo cải thiện Vòng 2 sẽ đối chiếu trên cùng phần việc tác giả (`L1/L2/L3`) chuẩn hóa theo `10` hộp và ghi rõ sự thay đổi vai K1/K2 khi phân tích.
