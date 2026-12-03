"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Vị trí (bắt đầu từ 0) của giao dịch đầu tiên, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa; không có thì -1."""
    # Trường hợp cơ sở: đã duyệt hết danh sách mà không tìm thấy
    if index >= len(codes):
        return -1

    # Nếu phần tử hiện tại khớp sau khi chuẩn hóa, trả về vị trí hiện tại
    if normalize(codes[index]) == normalize(target):
        return index

    # Phần ghép: tiến về cơ sở bằng cách tăng index lên 1
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    """Số giao dịch, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa."""
    # Trường hợp cơ sở: đã duyệt hết danh sách
    if index >= len(codes):
        return 0

    # Phần ghép: cộng 1 nếu phần tử hiện tại khớp, rồi cộng kết quả phần còn lại
    match = 1 if normalize(codes[index]) == normalize(target) else 0
    return match + count_matches(codes, target, index + 1)


def search_message(codes, target):
    """Thông báo cho nhân viên tổng đài."""
    normalized_target = normalize(target)
    if not normalized_target:
        return "Mã giao dịch trống, vui lòng nhập lại."

    pos = find_transaction(codes, normalized_target)
    if pos == -1:
        return f"Không tìm thấy giao dịch {normalized_target}."

    count = count_matches(codes, normalized_target)
    line_number = pos + 1
    if count > 1:
        return f"Tìm thấy {normalized_target} ở dòng {line_number} (mã xuất hiện {count} lần, cần kiểm tra trùng)."
    return f"Tìm thấy {normalized_target} ở dòng {line_number}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))
