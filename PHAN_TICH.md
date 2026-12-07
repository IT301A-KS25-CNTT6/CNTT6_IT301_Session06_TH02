
# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| ----------- | ----------------------- | ---------------------------- | --------------------------- |
| `make_hall(rows, cols)` | `rows`: số nguyên 1..26, `cols`: số nguyên 1..30 (không nhận `bool`) | Danh sách `R` hàng × `C` cột toàn `"."`, mỗi hàng là một list riêng | `ValueError("Kích thước phòng không hợp lệ")` khi sai kiểu, là `bool`, hoặc ngoài khoảng |
| `parse_seat(hall, text)` | `text`: chuỗi dạng 1 chữ cái A–Z + một hoặc nhiều chữ số (bỏ khoảng trắng hai đầu, chữ thường chuyển hoa) | Bộ `(row_idx, col_idx)` tính từ 0, ví dụ `"C5"` → `(2, 4)` | `"Ghế không hợp lệ"` khi không phải chuỗi / sai dạng; `"Ghế ngoài phòng chiếu"` khi hàng hoặc số ghế vượt phạm vi |
| `book(hall, text)` | `text`: chuỗi tên ghế (đã chuẩn hoá qua `parse_seat`) | Gán `hall[r][c] = "X"`, trả về tên ghế chuẩn (ví dụ `"A5"`) | Lỗi từ `parse_seat`; `"Ghế <GHẾ> đã có người đặt"` khi ghế đã là `"X"` |
| `cancel(hall, text)` | `text`: chuỗi tên ghế (đã chuẩn hoá qua `parse_seat`) | Gán `hall[r][c] = "."`, trả về tên ghế chuẩn | Lỗi từ `parse_seat`; `"Ghế <GHẾ> chưa được đặt"` khi ghế đang là `"."` |
| `free_count(hall)` | `hall`: list các hàng, mỗi ô `"."` hoặc `"X"` | Bộ `(số ghế trống, tổng số ghế)` | Không có bẫy (chỉ đếm) |
| `find_block(hall, k)` | `k`: số nguyên ≥ 1 (không nhận `bool`) | Bộ `(ghế đầu, ghế cuối)` của khối `k` ghế trống liền nhau đầu tiên, ví dụ `("A5", "A7")`; không có thì `None` | Trả `None` (không ném lỗi) khi `k` sai kiểu/là `bool`/`k < 1`, khi `hall` rỗng, hoặc `k > C` |
| `make_sample_hall()` | Không có tham số | Phòng mẫu 5 × 10, các ghế trong `BOOKED` đã được đặt | Dùng nội bộ `book`, nên có thể phát sinh lỗi của `book` |
| `render(hall)` | `hall`: list các hàng | Chuỗi nhiều dòng vẽ sơ đồ (mỗi hàng có nhãn `A`, `B`, …) và dòng cuối `MÀN HÌNH` | Không có bẫy |

## 2. Luồng chương trình

1. `main()` khởi tạo `hall = make_sample_hall()` (phòng 5 × 10 với các ghế `BOOKED` đã đặt).
2. Vào vòng lặp vô hạn: gọi `show_menu()` in menu 1–5, rồi đọc lựa chọn đã `strip()`.
3. Rẽ nhánh theo lựa chọn:
   - `"1"` — in `render(hall)`, gọi `free_count(hall)` và in `"Còn trống <free>/<total> ghế"`.
   - `"2"` — đọc tên ghế, `try` gọi `book(hall, text)`; thành công in `"Đã đặt ghế <GHẾ>."`, `ValueError` in `"Lỗi: <thông báo>"`.
   - `"3"` — đọc tên ghế, `try` gọi `cancel(hall, text)`; thành công in `"Đã hủy ghế <GHẾ>."`, `ValueError` in `"Lỗi: <thông báo>"`.
   - `"4"` — đọc `raw_k`, kiểm tra không rỗng và `isdigit()` (loại số thập phân/chữ cái), đổi sang `int`, kiểm tra `1 ≤ k ≤ 10`; gọi `find_block(hall, k)`:
     - `None` → in `"Không còn đủ ghế liền nhau"`;
     - ngược lại → in `"Gợi ý: <ghế đầu> đến <ghế cuối>"`.
     - Mọi vi phạm → `"Lỗi: Số người phải là số nguyên từ 1 đến 10"`.
   - `"5"` — in `"Chúc quý khách xem phim vui vẻ!"` rồi `break` thoát vòng lặp.
   - Khác — in `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."`.
4. Sau mỗi thao tác quay lại bước 2 cho tới khi người dùng chọn `"5"`.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

`make_hall` tạo `hall` là list chứa `R` tham chiếu tới `R` list hàng **khác nhau**:

```
hall ──► [ ──► hàng 0: [".", ".", ".", "."]
           ├─► hàng 1: [".", ".", ".", "."]     ← list mới, không dùng chung
           └─► hàng 2: [".", ".", ".", "."] ]
```

Mỗi hàng được tạo bằng `["."] * cols` **bên trong** vòng lặp `for r in range(rows)` rồi `hall.append(row)`. Vì vậy mỗi lần lặp sinh một list mới; các hàng không trỏ chung một đối tượng. Điều này tránh cái bẫy viết `[["."] * cols] * rows` — khi đó `hall[0] is hall[1]` là `True` và sửa một ghế sẽ đổi ở mọi hàng.

Kiểm chứng bằng `is`:

```python
hall = make_hall(3, 4)
hall[0] is hall[1]        # False  → mỗi hàng là một list riêng
hall[1] is hall[2]        # False
hall[0][1] = "X"
hall[1][1] == "."         # True   → đổi hàng A không ảnh hưởng hàng B
```

Các điểm tham chiếu khác cần lưu ý:

- `hall` là list các list (mutable). `book`/`cancel` sửa **tại chỗ** `hall[r][c]` nên mọi biến cùng trỏ tới `hall` đều thấy thay đổi; vì vậy chương trình chỉ giữ **một** `hall` trong suốt vòng lặp menu.
- `parse_seat`, `free_count`, `find_block` chỉ **đọc** `hall`, không tạo bản sao; các giá trị trả về là `tuple`/`int`/`str` (bất biến) nên không gây alias ngoài ý muốn.
- Trong một hàng, `["."] * cols` dùng chung **cùng một chuỗi** `"."`, nhưng chuỗi là bất biến và `book`/`cancel` **gán lại** ô (`hall[r][c] = "X"`) chứ không sửa chuỗi, nên an toàn.

## 4. Công thức chỉ số và Big-O

Chỉ số 0-based: hàng `r = ord(chữ_cái) - ord('A')`; số ghế `col_num = int(phần_số)`, cột `c = col_num - 1`. Nhãn ngược lại: `chr(ord('A') + r)` và `c + 1`.

| Thao tác | Big-O theo R, C | Lý do |
| --------- | --------------- | ------ |
| `make_hall` | O(R·C) | Tạo `R` hàng, mỗi hàng `C` ô `"."` |
| `parse_seat` | O(L), thực tế O(1) | `L` là độ dài chuỗi tên ghế; chỉ cắt khoảng trắng, `upper`, `isdigit`, `int` — tên ghế luôn ngắn |
| `book` | O(L) ≈ O(1) | Gọi `parse_seat` rồi kiểm tra/gán đúng một ô |
| `cancel` | O(L) ≈ O(1) | Gọi `parse_seat` rồi kiểm tra/gán đúng một ô |
| `free_count` | O(R·C) | Duyệt toàn bộ `R·C` ô để đếm `"."` và tổng |
| `find_block` | O(R·C) | Mỗi hàng duyệt một lượt trái → phải; dừng sớm khi gặp đủ `k` ghế, xấu nhất quét hết bảng |
| `make_sample_hall` | O(R·C + \|BOOKED\|·L) | Tạo bảng `R·C` rồi đặt từng ghế trong `BOOKED` |
| `render` | O(R·C) | Nối `C` ô cho mỗi hàng, `R` hàng, cộng dòng `MÀN HÌNH` |
