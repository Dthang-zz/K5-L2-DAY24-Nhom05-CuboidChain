# Nhật ký phiên làm việc · Day 24

- **Mã nhóm:** Nhom05 (`K5-L2`)
- **Hình thức thực hiện:** Cá nhân — Tạ Đức Thắng (`2A202603163`)
- **SEED:** `self-20261210-N05` *(bộ 18 frame tự chọn từ `Data-VF` `sequence_01`–`sequence_05`)*
- **SHA256 danh sách frame (`local/frames.txt`):** `28905aaab39234d2d2477f786e049190a490780deb30933e109f2e57a6d532c5`

## Phân công phần việc (Vòng 1 · `schedule.csv`)

| Phần việc | Danh sách 6 frame | T | K1 | K2 |
| :--- | :--- | :--- | :--- | :--- |
| `L1` | `s01f05 s01f25 s01f45 s05f10 s05f25 s03f29` | `Thang_1` | `Thang_2` | `Thang_3` |
| `L2` | `s02f10 s02f30 s04f15 s04f30 s05f35 s03f40` | `Thang_2` | `Thang_3` | `Thang_1` |
| `L3` | `s01f15 s02f20 s04f45 s05f00 s05f20 s03f10` | `Thang_3` | `Thang_1` | `Thang_2` |

## Phân công phần việc (Vòng 2 · `schedule_r2.csv` · Đổi chỗ K1 ↔ K2 lúc phút 145–150)

| Phần việc | Danh sách 6 frame | T *(giữ nguyên)* | K1 *(đổi từ K2)* | K2 *(đổi từ K1)* |
| :--- | :--- | :--- | :--- | :--- |
| `L1` | `s01f05 s01f25 s01f45 s05f10 s05f25 s03f29` | `Thang_1` | `Thang_3` | `Thang_2` |
| `L2` | `s02f10 s02f30 s04f15 s04f30 s05f35 s03f40` | `Thang_2` | `Thang_1` | `Thang_3` |
| `L3` | `s01f15 s02f20 s04f45 s05f00 s05f20 s03f10` | `Thang_3` | `Thang_2` | `Thang_1` |

- **Thay đổi quy trình Vòng 2:** Phê duyệt `ĐX-01..ĐX-04` trong [cr_form.csv](cr_form.csv) (ban hành [guideline_v1.md](guideline_v1.md)), áp dụng cổng QC bắt buộc bằng [checks.py](checks.py) (siết Đơn A `±5% / ±10%` trong `≤ 30 m`) trước mỗi lần chuyền lượt.

> **Ghi chú minh bạch:** Do làm cá nhân, 3 mã vai `Thang_1`, `Thang_2`, `Thang_3` tương ứng với 3 lượt tách biệt (Tác giả, Kiểm 1, Kiểm 2) do cùng học viên thực hiện tuần tự và xuất snapshot độc lập sau mỗi lượt.

## Vai phụ trách cố định

- **Guideline owner / Script lead / Audit lead / QA lead:** Tạ Đức Thắng (`2A202603163`)
