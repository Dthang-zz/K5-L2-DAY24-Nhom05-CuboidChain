# Báo cáo điểm yếu và cải thiện v1 · Nhóm 05 (`K5-L2`)

- **Nguồn đối chiếu hai vòng:**
  - Vòng 1: [audit_log_r1.csv](audit_log_r1.csv) (`82` dòng: `60` lượt 2, `22` lượt 3) · [audit_report_r1.json](audit_report_r1.json).
  - Vòng 2: [audit_log_r2.csv](audit_log_r2.csv) (`8` dòng: `4` lượt 2, `4` lượt 3; đầy đủ cột `co_bi_script_co`) · [audit_report_r2.json](audit_report_r2.json).
- **Khác biệt quy trình Vòng 2:** Giữ nguyên tác giả và `6` frame mỗi phần việc theo [schedule_r2.csv](schedule_r2.csv), **hoán đổi K1 ↔ K2** giữa các phần việc (`L1`: K1=`Thang_3`, K2=`Thang_2`; `L2`: K1=`Thang_1`, K2=`Thang_3`; `L3`: K1=`Thang_2`, K2=`Thang_1`). Áp dụng các đề xuất `ĐX-01..ĐX-04` ([cr_form.csv](cr_form.csv)), cổng QC [checks.py](checks.py) và siết Đơn A trong `≤ 30 m` ([guideline_v1.md](guideline_v1.md)).

---

## 1. Tổng hợp Vòng 2 (`audit_log_r2.csv`)

### Bảng 1 · Mã lỗi Vòng 2 × tác giả (`nguon_loi = "T"`)

| Tác giả (Phần việc cố định) | Số hộp V2 (`_T`) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng V2 (`T`) | Mật độ V2 (`lỗi / 10 hộp`) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Thang_1` (`L1`) | 89 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | **3** | `3/89 = 0.34` |
| `Thang_2` (`L2`) | 63 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | **2** | `2/63 = 0.32` (`E2`: `0/63 = 0.00`) |
| `Thang_3` (`L3`) | 53 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | **2** | `2/53 = 0.38` |
| **Cộng toàn nhóm** | **205** | **0** | **0** | **4** | **0** | **1** | **0** | **0** | **2** | **7** | **`7/205 = 0.34`** |

### Bảng 2 · Lỗi bị bỏ lọt & gây thêm × người kiểm 1 Vòng 2 (đã đổi cặp phần việc K1 ↔ K2)

| Người kiểm 1 | Phần việc V1 → V2 | Số hộp kiểm V2 | Bỏ lọt V2 (`T/PL`) | Gây thêm V2 (`K1`) | So với Vòng 1 (bỏ lọt / gây thêm) |
| :--- | :--- | ---: | ---: | ---: | :--- |
| `Thang_1` | `L3 → L2` | 63 | **1** (`#9661` `E3`) | **0** | Giảm từ `8` bỏ lọt, `1` gây thêm xuống `1` bỏ lọt, `0` gây thêm. |
| `Thang_2` | `L1 → L3` | 53 | **1** (`#9760` `E3`) | **0** | Giảm từ `4` bỏ lọt, `4` gây thêm xuống `1` bỏ lọt, `0` gây thêm. |
| `Thang_3` | `L2 → L1` | 90 | **1** (`#9558` `E3`) | **1** (`#9807` quên `E8`) | Giảm từ `4` bỏ lọt, `1` gây thêm xuống `1` bỏ lọt, `1` gây thêm. |
| **Cộng toàn nhóm** | — | **206** | **3** | **1** | Tổng bỏ lọt giảm **`16 → 3`** (`-81.3%`); gây thêm giảm **`6 → 1`** (`-83.3%`). |

---

## 2. Đánh giá mục tiêu cải thiện theo Rubric (thang `7` điểm)

Công thức chuẩn hóa theo [RUBRIC.md](../RUBRIC.md): `Tỷ lệ đạt = clip((Vòng 2 − Vòng 1) / (Mục tiêu − Vòng 1), 0, 1)`. Các chỉ số đều giữ nguyên định nghĩa, đơn vị (`lỗi / 10 hộp`) và cơ sở so sánh trên đúng phần việc tác giả không đổi (`L1`, `L2`, `L3`).

| Vai / Thành viên | Chỉ số & Cơ sở so sánh (cố định phần việc `T`) | Kết quả Vòng 1 | Mục tiêu chốt | Kết quả Vòng 2 | Tỷ lệ đạt mục tiêu |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `Thang_1` (`L1`) | Mật độ lỗi `nguon_loi="T"` trên `10` hộp ở `L1` | `18/92 = 1.96` | `≤ 0.50` | `3/89 = 0.34` | `(-1.62) / (-1.46)` → **`1.00` (`100%`)** |
| `Thang_2` (`L2`) | Mật độ lỗi `E2` (`nguon_loi="T"`) trên `10` hộp ở `L2` | `7/65 = 1.08` | `≤ 0.20` | `0/63 = 0.00` | `(-1.08) / (-0.88)` → **`1.00` (`100%`)** |
| `Thang_3` (`L3`) | Mật độ lỗi `nguon_loi="T"` trên `10` hộp ở `L3` | `12/58 = 2.07` | `≤ 0.50` | `2/53 = 0.38` | `(-1.69) / (-1.57)` → **`1.00` (`100%`)** |
| **Điểm cải thiện thành phần** | `7 × trung bình(tỷ lệ đạt của 3 vai)` | — | — | `7 × (1.00+1.00+1.00)/3` | **`7.00 / 7.00`** |

---

## 3. Đối chiếu phạm vi `≤ 30 m` (Đơn A) & chất lượng cuối Vòng 2 (`v1`)

| Chỉ số | Vòng 1 (`r1_K2 · v0`) | Vòng 2 (`r2_K2 · v1`) | Diễn giải chênh lệch |
| :--- | ---: | ---: | :--- |
| Số hộp trong `≤ 30 m` | `127` (`L1: 49, L2: 38, L3: 40`) | `127` (`L1: 49, L2: 38, L3: 40`) | `0` hộp thật bị xóa khi áp Đơn A; tập trung siết sai số `±5%/±10%` và sửa `#9555`, `#9558`, `#9647`, `#9661`, `#9760`, `#9583`, `#9596`, `#9707`. |
| Số hộp vùng `30–50 m` | `78` (`L1: 40, L2: 25, L3: 13`) | `79` (`L1: 41, L2: 25, L3: 13`) | `+1` hộp minivan trắng `#9807` ở `45.8 m` (`s01f05`), sửa ngược đầu `#9681` (`42.4 m`) & `#9745` (`39.1 m`) và `7` xe `w < 1.70 m`. |
| Tổng cuboid hoàn chỉnh | `205` (`18` frame) | `206` (`18` frame) | `mean|dz| = 0.0615 m` (trên `196` hộp có đủ nền `ground_z`), `2/196` hộp ở mức `0.201–0.2056 m`; cờ `checks.py`: `L1: 2, L2: 0, L3: 1` (đều là ngoại lệ đã xác minh ảnh). |

## 4. Ba kết luận định lượng sau Vòng 2

1. **Cổng QC tự động xóa sạch nhóm lỗi hình học hệ thống:** Việc chạy `checks.py` trước mọi lượt chuyền làm số lỗi tác giả toàn nhóm giảm **`84.1%`** (từ `44` lỗi / `215` hộp = `2.05` xuống `7` lỗi / `205` hộp = `0.34` lỗi trên `10` hộp), đưa `E1` (`6 → 0`), `E2` (`16 → 0`) và `E6` (`3 → 0`) về `0` ở lượt kiểm Vòng 2; đồng thời xử lý dứt điểm `4` xe `Car` bị ngược đầu `180°` từ `pre-label` (`#9555`, `#9558`, `#9681`, `#9745`).
2. **Đổi người kiểm (`K1 ↔ K2`) kết hợp đối chiếu camera giúp chặn sai sót gây thêm:** Tổng số lỗi K1 gây thêm giảm **`83.3%`** (`6 → 1` ca duy nhất là `#9807` thiếu `occluded`), và số lỗi K1 bỏ lọt giảm **`81.3%`** (`16 → 3` ca chiều cao/dài van & SUV `#9558`, `#9661`, `#9760` nằm ngoài vùng nhạy của script và được K2 bắt qua `cam01/cam06/cam07`).
3. **Thay đổi quy trình bám sát Đơn A nhưng giữ recall `50 m`:** Áp `ĐX-04` siết sai số `±5% / ±10%` trong `127` hộp `≤ 30 m` (co gọn `#9647` về `1.86×0.71×1.56 m`, nâng nóc `#9661` lên `1.68 m` và `#9760` lên `1.66 m`) trong khi bảo toàn toàn bộ `79` hộp `30–50 m`, giữ năng lực đối chiếu đầy đủ ở bước QC 5 và Gold ẩn.
