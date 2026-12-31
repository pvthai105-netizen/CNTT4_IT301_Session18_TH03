# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem lịch theo tiêu chí** | `criterion` (`str`: `"1"`, `"2"`, `"3"`) | Danh sách theo mẫu:<br>`<stt>. <mã> \| <giờ> \| P<phòng> \| <phim> \| <ghế> ghế` | `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` |
| **2. Đặt vé** | `code` (`str`, không phân biệt hoa/thường)<br>`seats_text` (`str`: số nguyên `1..ghế_trống`) | `Đã đặt vé suất <MÃ>, còn <ghế_còn_lại> ghế` | `Lỗi: Không có suất <MÃ>`<br>`Lỗi: Suất <MÃ> đã hết vé`<br>`Lỗi: Số vé phải từ 1 đến <ghế_trống>` |
| **3. Xem suất còn vé** | Không cần nhập thêm | Danh sách suất có `ghế > 0`, xếp như tiêu chí `"1"` | (Không có bẫy nhập liệu) |
| **4. Thoát** | `choice` (`str`: `"4"`) | `Tạm biệt!` (dừng chương trình) | — |
| **Sai menu chính** | `choice` (`str` khác `1..4`) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

*Dữ liệu mỗi suất:* `[mã, phim, giờ_HH:MM, phòng, ghế_trống]`.

## 2. Luồng chương trình

1. Khởi tạo `shows = make_shows()`.
2. Lặp `while True`: in menu chính (`show_menu()`), đọc `choice = input("Chọn chức năng: ").strip()`.
   - **`1`**: Nhập `criterion` → gọi `sort_shows(shows, criterion)` trong `try/except ValueError` → hợp lệ thì in bằng `show_rows(rows)`, lỗi thì in `Lỗi: ...`.
   - **`2`**: Nhập `code`, `seats_text` → gọi `book(shows, code, seats_text)` trong `try/except ValueError` → hợp lệ thì in số ghế còn lại, lỗi thì in `Lỗi: ...`.
   - **`3`**: Gọi `still_open(shows)` và in bằng `show_rows(rows)`.
   - **`4`**: In `Tạm biệt!` rồi `break`.
   - **Khác**: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

| Tiêu chí | Ý nghĩa | Khóa tuple `key=lambda show: ...` |
|---|---|---|
| `"1"` | Giờ tăng, cùng giờ thì phòng tăng | `(show[2], show[3])` |
| `"2"` | Ghế trống giảm, cùng ghế thì giờ tăng, rồi phòng tăng | `(-show[4], show[2], show[3])` |
| `"3"` | Tên phim A–Z, cùng phim thì giờ tăng | `(show[1], show[2])` |

### Chạy tay tiêu chí `"2"` trên `make_shows()`
Tính khóa `(-show[4], show[2], show[3])` cho từng suất:
- `S01` (`19:30`, P3, 42 ghế) → `(-42, "19:30", 3)`
- `S02` (`09:15`, P1, 120 ghế) → `(-120, "09:15", 1)`
- `S03` (`09:15`, P2, 42 ghế) → `(-42, "09:15", 2)`
- `S04` (`21:50`, P1, 0 ghế) → `(0, "21:50", 1)`
- `S05` (`14:00`, P2, 80 ghế) → `(-80, "14:00", 2)`
- `S06` (`19:30`, P1, 42 ghế) → `(-42, "19:30", 1)`

Xếp tuple **tăng dần** từ trái sang phải (số nhỏ đứng trước):
1. `S02` — `(-120, "09:15", 1)`
2. `S05` — `(-80, "14:00", 2)`
3. `S03` — `(-42, "09:15", 2)` *(cùng 42 ghế, `09:15 < 19:30`)*
4. `S06` — `(-42, "19:30", 1)` *(cùng 42 ghế, cùng `19:30`, `P1 < P3`)*
5. `S01` — `(-42, "19:30", 3)`
6. `S04` — `(0, "21:50", 1)`

→ Thứ tự kết quả: **`["S02", "S05", "S03", "S06", "S01", "S04"]`**.

## 4. Vì sao `reverse=True` sai

`reverse=True` đảo ngược chiều của **toàn bộ** tuple khóa chứ không riêng phần tử đầu tiên. Với tiêu chí `"2"`, nếu viết `sorted(shows, key=lambda s: (s[4], s[2], s[3]), reverse=True)` thì cả **giờ chiếu lẫn phòng** đều bị xếp giảm dần.

- Sai với 3 suất cùng `42` ghế: `S01 (19:30, P3) → S06 (19:30, P1) → S03 (09:15, P2)`.
- Đúng khi chỉ đổi dấu `-show[4]` (không dùng `reverse`): `S03 (09:15, P2) → S06 (19:30, P1) → S01 (19:30, P3)`.

## 5. Big-O, `sorted` và `list.sort()`

- **Độ phức tạp (Timsort trong Python):**
  - Thời gian: trung bình và xấu nhất $O(n \log n)$, tốt nhất $O(n)$ khi dữ liệu gần như đã có thứ tự.
  - Bộ nhớ phụ: $O(n)$.
- **Phân biệt `sorted()` và `list.sort()`:**
  - `sorted(shows, key=...)`: trả về **list mới**, giữ nguyên danh sách gốc `shows` → phù hợp yêu cầu bài toán (`check_sort` kiểm tra `shows == snapshot`).
  - `shows.sort(key=...)`: sửa **trực tiếp tại chỗ** trên `shows` và trả về `None` → làm hỏng thứ tự lịch gốc nên không dùng trong bài này.
