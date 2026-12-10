# Quyết định nghiệm thu QC 5 · Nhóm 05 (`K5-L2`)

## Quyết định: **Rework**

Quyết định này đi theo thứ tự luật ở mục 8.5 của hướng dẫn lab (bản v1):

1. **Lượt quét frame đã xác minh 2 ca E5 nặng (≤ 30 m)**: `s01f45` (người áo đỏ ở 23,0 m, `L1`) và `s03f40` (người lái xe máy ở 25,8 m, `L2`). Chỉ cần một ca là phải **Rework**, kể cả khi mẫu hộp đạt.
2. Mẫu cuboid cũng không đạt: **5/63 = 7,9 %** lỗi chính, vượt ngưỡng 5 % (khoảng tin cậy Wilson 95 %: 3,4–17,3 %). Mẫu không có lỗi nặng.

## Lô đã khóa

| Trường | Giá trị |
| --- | --- |
| Mã lô và nhóm | Nhom05 · `L1`, `L2`, `L3` · 18 frame · 206 cuboid |
| Task/job và nguồn manifest | 3 task CVAT local (mỗi phần việc 6 frame); danh sách frame trong `schedule_r2.csv` |
| Mã băm bộ snapshot v1 (SHA-256) | `r2_L1_K2.csv` `512765b7…91d8abd` · `r2_L2_K2.csv` `7908687f…450293b` · `r2_L3_K2.csv` `c381e28d…af0be652` · cả bộ `e2ff9671…50549b4a` |
| Phiên bản guideline | `guideline_v1.md` (SHA-256 `86ad9dc9…3ad144d4`), áp `ĐX-01..ĐX-04` và Đơn A |
| Người ký và thời điểm | Tạ Đức Thắng (QA lead) · 17:30, 10/12/2026 |
| Tổng số frame trong lô | 18 |
| Đã đối chiếu đúng phiên bản và phạm vi | Đã đối chiếu: mọi dòng trong hai CSV đều thuộc `r2_L*_K2.csv` và nằm trong 50 m |

## Mẫu cuboid (`qc5.csv`)

| Chỉ số | Giá trị |
| --- | ---: |
| Số cuboid duy nhất đã kiểm | 63 |
| Lỗi nặng | 0 |
| Lỗi chính | 5 (`E3` × 4, `E7` × 1) |
| Lỗi nhẹ | 2 (`E8`) |
| Cuboid chờ phân xử | 1 (`s01f05 #9559`) |
| Số cuboid ở phần việc ít mẫu nhất | 21 (mỗi phần việc 21) |
| Cuboid trong frame bẫy | 19 |
| Truck/Bus và dải 30–50 m | Đủ: 1 Truck (`#9795`), 24 hộp trong dải 30–50 m |

**Cách lấy mẫu:** seed `24105`. Mỗi phần việc lấy 21 hộp. Đầu tiên bốc 3 hộp trong frame khó, sau đó chia phần còn lại theo hai dải ≤ 30 m và 30–50 m, tỷ lệ theo số hộp của từng dải (mỗi phần việc ít nhất 4 hộp ở dải 30–50 m). Frame khó: vì làm cá nhân nên không có coach chỉ định. Nhóm tự chọn frame có nhiều lỗi nhất ở vòng 1 của mỗi phần việc: `s01f05` (11 lỗi), `s04f30` (6 lỗi), `s02f20` (9 lỗi). Mỗi hộp được xem trên camera (chiếu khung 3D lên 1–2 camera), BEV và Side, rồi đo bằng `checks.py`: số điểm, đáy so với mặt đường, điểm vượt nóc và hướng so với làn.

| Phần việc | Mẫu | Chính | Nhẹ | Chờ |
| --- | ---: | ---: | ---: | ---: |
| `L1` | 21 | 2 (`#9807`, `#9621`) | 1 | 1 |
| `L2` | 21 | 1 (`#9706`) | 0 | 0 |
| `L3` | 21 | 2 (`#9743`, `#9768`) | 1 | 0 |

## Quét frame (`qc5-frames.csv`)

| Chỉ số | Giá trị |
| --- | ---: |
| Số frame trong danh sách quét | 6 (2 frame mỗi phần việc) |
| Số frame đã quét | 6 |
| Số frame có E5 đã xác minh | 3 (`s01f45`, `s03f40`, `s01f15`) |
| Phát hiện E5 nặng (≤ 30 m) | 2 |
| Phát hiện E5 chính (> 30 đến 50 m) | 2 |
| Phát hiện chờ phân xử | 1 (`s05f20`, nghi người sau hàng rào ở 14,8 m) |
| Danh sách quét có ≥ 1 frame mỗi phần việc | Có |
| Hai CSV khớp phạm vi, không trùng và có bằng chứng | Có |

**Cách chọn frame:** mỗi phần việc lấy frame có ít hộp nhất (`s03f29`, `s03f40`, `s05f20`) và một frame bốc ngẫu nhiên (seed `24106`: `s01f45`, `s05f35`, `s01f15`). Trên mỗi frame, gom các cụm điểm phi mặt đất trong 50 m nằm ngoài mọi hộp, giữ các cụm có dạng xe hoặc người, rồi chiếu từng cụm lên camera. Kết quả: 52 cụm được xem, 47 cụm là cây, hàng rào hoặc cột.

## Hành động tiếp theo

1. Thêm hộp cho 4 vật đã xác minh: `F01` và `F03` (E5 nặng), `F02` và `F05` (E5 chính). Sau đó quét lại toàn bộ 18 frame theo cùng cách, vì 3/6 frame đã quét đều có E5.
2. Sửa chiều cao của `#9621`, `#9706`, `#9768` và `#9807`: kéo nóc tới điểm cao nhất ở góc nhìn Side, giữ đáy. Dời tâm `#9743` theo camera. Bổ sung cổng kiểm "điểm vượt nóc hộp > 0,08 m" vào `checks.py`, vì `R_SIZE` và `R_KHUNG_CHUAN` chỉ so với bảng kích thước nên đã bỏ lọt cả 4 ca E3.
3. Đưa `#9559` (Cyclist nghi trùng hàng rào cây) và `F04` cho coach phân xử, kèm ảnh camera local.
4. Sau khi sửa, lấy mẫu QC 5 mới với seed khác. Không thay đổi bộ `r2_L*_K2.csv` đã khóa cho lần so Gold này.
