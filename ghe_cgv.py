"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt).
Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""


BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ").
    """
    # Kiểm tra rows: phải là số nguyên, không phải boolean, và trong khoảng 1-26
    if isinstance(rows, bool) or not isinstance(rows, int) or rows < 1 or rows > 26:
        raise ValueError("Kích thước phòng không hợp lệ")
    # Kiểm tra cols: phải là số nguyên, không phải boolean, và trong khoảng 1-30
    if isinstance(cols, bool) or not isinstance(cols, int) or cols < 1 or cols > 30:
        raise ValueError("Kích thước phòng không hợp lệ")

    hall = []
    for r in range(rows):
        # Tạo mới list cho mỗi hàng (không dùng chung tham chiếu)
        row = ["."] * cols
        hall.append(row)

    return hall


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0.
    Sai dạng (một chữ cái rồi số nguyên) báo ValueError("Ghế không hợp lệ").
    Hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu").
    """
    # Kiểm tra text phải là chuỗi
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    # Cắt khoảng trắng đầu/cuối và chuyển sang CHỦ HOA
    s = text.strip().upper()

    # Kiểm tra định dạng: đúng 1 chữ cái A-Z theo sau là 1 hoặc nhiều chữ số
    if len(s) < 2:
        raise ValueError("Ghế không hợp lệ")

    row_ch = s[0]
    col_part = s[1:]

    # Kiểm tra row_ch nằm trong A-Z và col_part toàn là chữ số (0-9)
    if row_ch < 'A' or row_ch > 'Z' or not col_part.isdigit():
        raise ValueError("Ghế không hợp lệ")

    # Đổi sang chỉ số 0-based và kiểm tra phạm vi phòng chiếu
    row_idx = ord(row_ch) - ord('A')
    col_num = int(col_part)
    col_idx = col_num - 1

    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0

    # Kiểm tra phạm vi phòng chiếu
    if row_idx < 0 or row_idx >= num_rows or col_num < 1 or col_num > num_cols:
        raise ValueError("Ghế ngoài phòng chiếu")

    return (row_idx, col_idx)


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt").
    Trả về tên ghế chuẩn ("C5").
    """
    (r, c) = parse_seat(hall, text)
    seat_name = chr(ord('A') + r) + str(c + 1)

    # Kiểm tra xem ghế đã được đặt chưa
    if hall[r][c] == "X":
        raise ValueError("Ghế " + seat_name + " đã có người đặt")

    hall[r][c] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt").
    Trả về tên ghế chuẩn.
    """
    (r, c) = parse_seat(hall, text)
    seat_name = chr(ord('A') + r) + str(c + 1)

    # Kiểm tra xem ghế chưa được đặt (chưa có người)
    if hall[r][c] != "X":
        raise ValueError("Ghế " + seat_name + " chưa được đặt")

    hall[r][c] = "."
    return seat_name


def free_count(hall):
    """Trả về (số ghế trống, tổng số ghế)."""
    free = 0
    total = 0

    for row in hall:
        for cell in row:
            total += 1
            if cell == ".":
                free += 1

    return (free, total)


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt.

    NẾU k KHÔNG là số nguyên (hoặc là boolean) HOẶC k < 1:
        TRẢ VỀ None

    NẾU hall rỗng HOẶC hall[0] rỗng:
        TRẢ VỀ None

    NẾU k > num_cols:
        TRẢ VỀ None
    """
    # Kiểm tra k phải là số nguyên và không phải boolean, và k >= 1
    if isinstance(k, bool) or not isinstance(k, int) or k < 1:
        return None

    # Kiểm tra hall rỗng
    if len(hall) == 0 or len(hall[0]) == 0:
        return None

    num_cols = len(hall[0])

    # Kiểm tra k > num_cols
    if k > num_cols:
        return None

    # Duyệt từng hàng từ trên xuống dưới, mỗi hàng đúng 1 lượt
    for r, row in enumerate(hall):
        streak = 0
        start_c = 0

        # Duyệt từ trái sang phải trong hàng
        for c, cell in enumerate(row):
            if cell == ".":
                # Bắt đầu chuỗi mới
                if streak == 0:
                    start_c = c
                streak += 1

                # Đã tìm thấy k ghế trống liền nhau
                if streak == k:
                    row_label = chr(ord('A') + r)
                    start_seat = row_label + str(start_c + 1)
                    end_seat = row_label + str(c + 1)
                    return (start_seat, end_seat)
            else:
                # Gặp ghế đã đặt ("X") -> reset chuỗi ghế trống liền nhau
                streak = 0

    # Không tìm thấy khối k ghế trống liền nhau
    return None