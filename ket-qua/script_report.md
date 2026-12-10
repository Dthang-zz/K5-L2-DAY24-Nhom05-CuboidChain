# Báo cáo Sprint Script kiểm tự động · Nhóm 05 (`K5-L2`)

- **Script:** [checks.py](checks.py) (`8` luật `rule_*`, gồm `3` luật starter và `5` luật mới)
- **Nguồn đối chiếu:** [audit_log_r1.csv](audit_log_r1.csv) (`82` dòng lỗi ở Vòng 1) và `6` snapshot trước lượt kiểm (`r1_L1_T`, `r1_L1_K1`, `r1_L2_T`, `r1_L2_K1`, `r1_L3_T`, `r1_L3_K1`) theo [schedule.csv](schedule.csv).
- **Kết quả máy chạy:** [script_eval_r1.json](script_eval_r1.json) · Cờ chi tiết: [flags_eval_r1.csv](flags_eval_r1.csv).

---

## 1. Danh sách 8 luật trong `ket-qua/checks.py`

| Luật | Nhóm | Mã lỗi | Tiêu chí định lượng |
| :--- | :--- | :--- | :--- |
| `R_DAY` | Starter | `E2` | Khi `ground_z(box)` có `>= 12` điểm nền cục bộ, gắn cờ nếu `|(z - h/2) - ground_z| > 0.30 m`. |
| `R_SIZE` | Starter | `E3` | Kích thước `(l, w, h)` vượt khoảng Bảng 4.3 (nới `±15%` ở v0; sau `ĐX-04`/Đơn A trong v1 siết còn **`±5%` xe con/tải/buýt** và **`±10%` Cyclist/Pedestrian** khi `≤ 30 m`). |
| `R_PTS` | Starter | `E6` | Số điểm LiDAR bên trong hộp `< 5`. |
| `R_KHUNG_CHUAN` | Mới | `E3` | Kích thước `(l, w, h)` vượt ngoài dải Bảng 4.3 gốc (không nới `±15%`), bắt các hộp `Car` bị co ngắn/hẹp (`l < 3.80 m`, `w < 1.70 m`, `h < 1.40 m`) vốn lọt qua `R_SIZE`. |
| `R_HUONG_XE` | Mới | `E1` | Với `Car`/`Truck`/`Bus`, bỏ phiếu cùng hướng vs ngược hướng (`>= 150°`) trên cùng dải mặt đường không bị dải phân cách cứng chắn (`du <= 42 m, dv <= 2.75 m` hoặc lân cận `du <= 20 m, dv <= 3.20 m`); gắn cờ khi `opp_votes > same_votes` (hoặc hòa có cặp sát `dv <= 1.65 m`), hoặc xoay xiên `28°–72°` so với trục của `>= 2` xe đồng hướng gần kề. |
| `R_RONG_TAM` | Mới | `E7` / `E6` | Đếm điểm phi mặt đất (`z > ground + 0.18 m`) bên trong hộp; nếu `< 5` điểm phi mặt đất: trả `E7` khi vùng mở rộng `+2.5 m` có cụm `>= 12` điểm vật thể (hộp lệch tâm khỏi vật thật), trả `E6` khi chỉ có điểm mặt đất (`len(ip) >= 5`). |
| `R_HANG_RAO_CAY` | Mới | `E6` | Bắt 3 dạng hộp ma: (a) vật cản chạy liên tục vượt cả hai đầu `±u` (`>= max(35, 0.40 * ng_in)`) không có xe nối đuôi; (b) chùm điểm cột/cây nối liền từ vùng sát nóc lên quá nóc `+0.85..+3.20 m` không có khoảng hở; (c) hộp `Bus`/`Truck` có `>= 40` điểm thấp nhưng `< 3` điểm ở nửa trên thân hộp. |
| `R_CHONG_HOP` | Mới | `E6` | Kiểm chồng lấn BEV với hộp lân cận trong `12 m`: gắn cờ khi `BEV-IoU > 0.15` hoặc `inter / min(area_a, area_b) > 0.35`. |

---

## 2. Kết quả đo trên bộ Vòng 1 (`script_eval.py`)

- **Tổng hợp:** `audit_so_duoc = 78` (`4` dòng `E5` tại lượt 2 của `L1` không có `box_id` nằm trong `audit_ngoai_mau`), tổng số cờ = `126`, khớp = `54`.
  - **Baseline `checks_starter.py` (`3` luật):** `khop = 17`, `co = 29` → Recall = **`17/78 = 0.218`**, Precision tối thiểu = **`17/29 = 0.586`**.
  - **Hồ sơ `checks.py` (`8` luật):** `khop = 54`, `co = 126` → Recall = **`54/78 = 0.692`** (`+0.474` so với starter), Precision tối thiểu = **`54/126 = 0.429`**.

### Bảng 1 · Recall và Precision tối thiểu theo mã lỗi

| Mã lỗi | Audit (`mẫu số Recall`) | Cờ (`mẫu số Precision`) | Khớp (`tử số`) | Recall (`khop / audit`) | Precision tối thiểu (`khop / co`) | Ghi chú |
| :--- | ---: | ---: | ---: | ---: | ---: | :--- |
| `E1` | 7 | 27 | 6 | `6/7 = 0.857` | `6/27 = 0.222` | Trong `21` cờ chưa khớp có `6` cờ trên `3` xe thực sự ngược đầu bị Vòng 1 bỏ sót (`#9555`, `#9681`, `#9745`). |
| `E2` | 17 | 28 | 17 | `17/17 = 1.000` | `17/28 = 0.607` | Bắt đủ 100% ca sai đáy trong nhật ký. |
| `E3` | 27 | 54 | 23 | `23/27 = 0.852` | `23/54 = 0.426` | `4` ca lọt đều có kích thước bên trong Bảng 4.3 (`l = 3.81–3.94 m`) nhưng hơi hụt đầu/đuôi xe. |
| `E4` | 2 | 0 | 0 | `0/2 = 0.000` | **`0/0 = null`** | Chưa viết luật phân loại từ camera; giữ `null` do không phát cờ `E4` nào (`co = 0`). |
| `E6` | 14 | 14 | 6 | `6/14 = 0.429` | `6/14 = 0.429` | Cải thiện từ `0/14` của starter lên `6/14`; `4` ca `E6` khác có đáy lệch cũng được `R_DAY` bắt (khác mã `E2`). |
| `E7` | 3 | 3 | 2 | `2/3 = 0.667` | `2/3 = 0.667` | `1` ca còn lại (`#9739` lệch `+0.65 m` ngang) vẫn còn `25` điểm trong hộp nên chưa kích hoạt `R_RONG_TAM`. |
| `E8` | 8 | 0 | 0 | `0/8 = 0.000` | **`0/0 = null`** | Thuộc tính che khuất cần đối chiếu ảnh camera; giữ `null` do `co = 0`. |
| **Tổng** | **78** | **126** | **54** | **`54/78 = 0.692`** | **`54/126 = 0.429`** | Chưa tính `4` dòng `E5` ngoài mẫu (thiếu `box_id` trước lượt thêm hộp). |

### Bảng 2 · Kết quả theo từng luật

| Luật | Số cờ (`mẫu số`) | Khớp (`tử số`) | Precision tối thiểu (`khop / co`) | Nhận xét hiệu quả |
| :--- | ---: | ---: | ---: | :--- |
| `R_RONG_TAM` | 3 | 2 | `2/3 = 0.667` | Rất sắc bén; `1` cờ còn lại (`r1_L2_T #9712`) đúng là lỗi `E7` thật có từ lượt T nhưng bị K1 bỏ lọt nên chưa ghi ở lượt 2. |
| `R_DAY` | 28 | 17 | `17/28 = 0.607` | Mạnh nhất về ổn định (`100%` recall `E2`), thêm một số cờ `E6` lơ lửng (`#9600`, `#9668`, `#9746`, `#9781`). |
| `R_HANG_RAO_CAY` | 13 | 6 | `6/13 = 0.462` | Bắt tốt hàng rào `#9779`, `#9721`, tán cây `#9746`, `#9802`, `#9781`, và bó vỉa Bus `#9794`. |
| `R_KHUNG_CHUAN` | 54 | 23 | `23/54 = 0.426` | Nhảy vọt từ `0/27` (`R_SIZE`) lên `23/27` (`85.2%`); còn `10` xe ở bản K2 có `w = 1.66–1.699 m` hẹp nhẹ `1–4 cm` cần rà ở Vòng 2. |
| `R_HUONG_XE` | 27 | 6 | `6/27 = 0.222` | Bắt `6/7` (`#9654`, `#9697`, `#9699`, `#9709`, `#9742`, `#9778`) và **phát hiện thêm 3 xe ngược đầu thật bị cả Vòng 1 bỏ sót** (`#9555`, `#9681`, `#9745`). |
| `R_PTS` | 1 | 0 | `0/1 = 0.000` | Cờ `r1_L1_K1 #9580` gán nhầm mã `E6` trong khi lỗi thật đã sửa thành `E7` (được `R_RONG_TAM` bắt khớp `100%`). |
| `R_SIZE` | 2 *(sau Đơn A)* | 2 | `2/2 = 1.000` | Sau khi siết ngưỡng Đơn A `±5%/±10%` (`≤ 30 m`), `R_SIZE` bắt trúng `2/2` ca hụt chiều dài/rộng ở cự ly gần (`s03f10 #9747` `5.9 m`, `s05f20 #9787` `20.7 m`); ở ngưỡng `±15%` v0 là `0/0 = null`. |
| `R_CHONG_HOP` | 0 | 0 | **`0/0 = null`** | Các lượt Vòng 1 không còn cặp hộp chồng `IoU > 0.15`; minh họa bằng ca tự tạo bên dưới. |

---

## 3. Cập nhật Đơn A (`ĐX-04`) và Cổng QC ở Vòng 2 (`script_eval_r2.json`)

- **Thay đổi quy trình từ `cr_form.csv` (`ĐX-04`):** Trong [checks.py](checks.py), `Context.size_range(cls, dist)` siết dung sai còn `±5%` cho `Car`/`Truck`/`Bus` và `±10%` cho `Cyclist`/`Pedestrian` trong dải trọng tâm `≤ 30 m`, giữ nguyên `±15%` ở vùng `30–50 m`.
- **Thực thi cổng QC ở Vòng 2 ([script_eval_r2.json](script_eval_r2.json)):**
  - Tổng hợp trên `6` snapshot trước lượt kiểm Vòng 2 (`r2_L{1,2,3}_{T,K1}.csv`): `audit_so_duoc = 7`, `audit_ngoai_mau = {"E5": 1}` (`s01f05` minivan trắng `45.8 m`), tổng số cờ = **`6`** (`E1 / R_HUONG_XE`: `2` cờ lặp trên `#9586`; `E6 / R_HANG_RAO_CAY`: `4` cờ lặp trên `#9559`, `#9744`), `khop = 0`.
  - **Lý giải chỉ số `recall = 0/7 = 0.0` và `precision_toi_thieu = 0/6 = 0.0` (`E1/E6 recall = 0/0 = null`, `E3/E8 precision = 0/0 = null`) ở Vòng 2:** Do cả `3` tác giả đều chạy cổng QC `checks.py` để sửa sạch lỗi hình học (`#9555`, `#9558`, `#9681`, `#9745`, toàn bộ `w < 1.70 m` và `|dz| > 0.20 m`) **trước khi xuất bản `_T`**, không còn lỗi `E1`, `E2`, `E6`, `E7` lọt sang `_T`/`_K1` (`audit = 0`). Toàn bộ `8` dòng trong [audit_log_r2.csv](audit_log_r2.csv) đều mang `co_bi_script_co = khong` (chủ yếu là chỉnh nóc van/SUV `#9558, #9661, #9760`, co gọn Cyclist `#9647` và bật `occluded` trên cam `#9707, #9731, #9807`), cho thấy script và người kiểm bổ trợ nhau rõ rệt.
  - **Trạng thái cổng QC cuối Vòng 2 (`r2_L{1,2,3}_K2.csv` · `v1`):** `L1`: `2` cờ ngoại lệ đã xác minh ảnh (`#9559`, `#9586`), `L2`: `0` cờ, `L3`: `1` cờ ngoại lệ đã xác minh (`#9744`) — tổng `3` cờ ngoại lệ trên `206` cuboid, **không còn lỗi hình học `checks.py` thực sự nào tồn đọng**.

---

## 4. Minh họa qua `bev_viz.py` (cờ đúng, lỗi bỏ sót và cờ nhầm)

Đã chạy `scripts/bev_viz.py` xuất trực tiếp `ket-qua/bev/{r1_L1_T, r1_L1_K1, r1_L2_K1, r1_L3_K1}` để mở và xác minh từng cờ:

### 4.1 Ba ví dụ cờ đúng tiêu biểu (`khop_audit=1`)
1. **`R_HUONG_XE` — `r1_L1_T / s05f25 #9654` (`Car`, `yaw = 90°`):** Hình BEV cho thấy mũi tên hướng `+y` (`90°`) quay ngược hẳn đối với cụm xe cùng trục trên làn (`~270°`); khớp lỗi `E1` nặng trong audit.
2. **`R_RONG_TAM` — `r1_L2_K1 / s04f30 #9712` (`Cyclist`, `46` điểm mặt đất):** Trên ảnh Side view của `bev_viz.py`, tất cả `46` điểm đều nằm bệt trên vạch nền `ground ≈ -1.71 m` (`0` điểm phi mặt đất), trong khi cụm điểm xe máy thật lệch ngay sang phải (`x ≈ -4.55, y ≈ 6.45`); khớp lỗi `E7`.
3. **`R_HANG_RAO_CAY` — `r1_L3_K1 / s05f00 #9779` (`Car`, `762` điểm):** BEV cho thấy hộp nằm kẹp giữa hàng rào cây xanh dải phân cách chạy dài hai đầu không ngắt quãng (`1253` điểm phía trước và `533` điểm phía sau), đồng thời Side view có điểm vọt cao lên tán cây `+1.8..+3.0 m`; khớp lỗi `E6`.

### 4.2 Các cờ `khop_audit=0` đã mở kiểm chứng bằng `bev_viz.py`
- **Lỗi thật Vòng 1 cùng bỏ sót (KHÔNG phải cờ nhầm):**
  - `r1_L1_T / s01f05 #9555` (`E1/R_HUONG_XE`, `yaw = 90°`): xe xanh cận cảnh đi cùng chiều `-y` với ego và `4` xe lân cận (`268–275°`), nhưng hộp `pre-label` quay ngược `90°` suốt cả 3 lượt Vòng 1.
  - `r1_L2_K1 / s02f30 #9681` (`E1/R_HUONG_XE`, `yaw = 264°`) và `r1_L3_K1 / s02f20 #9745` (`E1/R_HUONG_XE`, `yaw = 268°`): đều là xe đi chiều đối diện `+y` (`~90°` giống các xe trước/sau cùng dải đường) nhưng giữ nguyên góc ngược của `pre-label`. Cả `3` ca này được đưa ngay vào danh sách sửa qua cổng QC ở **Vòng 2**.
- **Hai ví dụ cờ nhầm thật sự (`false positive`):**
  1. **`R_HUONG_XE` — `r1_L1_T / s01f25 #9586` (`Car`, `yaw = 218°`, `3245` điểm):** Ảnh BEV cho thấy thân hộp ôm khít cụm điểm L-shape của xe đang rẽ trái trong ngã tư rộng, không sai hướng; bị gắn cờ do góc rẽ lệch `55°` so với trục đường thẳng của cụm xe chờ đèn đỏ xung quanh.
  2. **`R_HANG_RAO_CAY` — `r1_L1_T / s01f05 #9559` (`Cyclist`, `yaw = 264°`, `67` điểm):** Cụm `Cyclist` thật di chuyển ngay sát hàng bụi cây vỉa hè phải nên vùng mở rộng dọc trước/sau hộp thu vào nhiều điểm lá liên tục (`55` điểm trước, `103` điểm sau) gây báo nhầm `E6`. (Tương tự `s02f20 #9744`, `Cyclist` đỗ cạnh cột biển báo vươn cao lên `+3 m`).

### 4.3 Ca tự tạo minh họa luật có `co = 0` (tách riêng ngoài số đo Vòng 1)
Do bộ Vòng 1 không phát sinh cờ thực tế cho `R_CHONG_HOP` và `R_SIZE` (`co = 0/0 = null`), đã chạy thử kiểm tra đơn vị trên hai hộp giả lập tại `s01f05`:
- **`R_CHONG_HOP`:** cặp `syn_1` (`Car 4.2×1.8 m` tại `(10.0, 0.0)`) và `syn_2` (`Cyclist 1.9×0.8 m` tại `(10.3, 0.2)`) có `BEV-IoU = 0.201` và `inter / min_area = 1.000` → trả `['E6']` cho cả hai hộp.
- **`R_SIZE`:** hộp `syn_3` (`Car 2.9×1.3×1.1 m` tại `(20.0, 0.0)`) nhỏ hơn cả khoảng nới ±15% (`3.23–6.10 × 1.45–2.42 × 1.19–2.42 m`) → trả `['E3']`.
