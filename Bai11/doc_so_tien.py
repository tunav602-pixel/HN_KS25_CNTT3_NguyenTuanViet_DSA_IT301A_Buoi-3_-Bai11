"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""


DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""
    if digits == "":
        return None

    last_char = digits[-1]
    if last_char not in DIGITS:
        return None

    if len(digits) == 1:
        return DIGITS.index(last_char)

    prefix_val = digits_value(digits[:-1])
    if prefix_val is None:
        return None
    return prefix_val * 10 + DIGITS.index(last_char)


def parse_amount(text):
    """Số tiền (số nguyên) từ chuỗi người dùng nhập, ví dụ " 1.234.567đ " thành 1234567; không hợp lệ trả về None."""
    if not isinstance(text, str):
        return None

    cleaned = text.strip()
    if cleaned.endswith("đ"):
        cleaned = cleaned[:-1].rstrip()

    if cleaned == "":
        return None

    groups = cleaned.split(".")
    if len(groups) == 1:
        return digits_value(groups[0])

    if not (1 <= len(groups[0]) <= 3):
        return None

    for group in groups[1:]:
        if len(group) != 3:
            return None

    pure_digits = "".join(groups)
    return digits_value(pure_digits)

def total_amounts(texts):
    """Bộ (tổng các số tiền hợp lệ, số dòng không hợp lệ) của list chuỗi texts."""
    if len(texts) == 0:
        return (0, 0)

    rest_total, rest_invalid = total_amounts(texts[1:])
    current_amount = parse_amount(texts[0])
    if current_amount is None:
        return (rest_total, rest_invalid + 1)
    return (rest_total + current_amount, rest_invalid)


if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))