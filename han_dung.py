"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    error_msg = "Ngày phải có dạng YYYY-MM-DD hợp lệ"
    if not isinstance(text, str):
        raise ValueError(error_msg)

    cleaned = text.strip()
    # Kiểm tra đúng 10 ký tự dạng YYYY-MM-DD với dấu '-' tại vị trí 4 và 7
    if len(cleaned) != 10 or cleaned[4] != "-" or cleaned[7] != "-":
        raise ValueError(error_msg)

    year_str, month_str, day_str = cleaned[:4], cleaned[5:7], cleaned[8:]
    # Chỉ chấp nhận chữ số ASCII '0'-'9' ở các phần năm, tháng, ngày
    for part in (year_str, month_str, day_str):
        if not all("0" <= ch <= "9" for ch in part):
            raise ValueError(error_msg)

    year = int(year_str)
    month = int(month_str)
    day = int(day_str)
    if not (2020 <= year <= 2040 and 1 <= month <= 12 and 1 <= day <= 31):
        raise ValueError(error_msg)

    return cleaned


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    clean_code = code.strip().upper() if isinstance(code, str) else ""
    if not clean_code:
        raise ValueError("Mã lô không được để trống")

    # Kiểm tra trùng mã lô trước khi thay đổi danh sách kho
    for existing_lot in lots:
        if existing_lot[0].strip().upper() == clean_code:
            raise ValueError(f"Mã lô đã có: {clean_code}")

    clean_drug = drug.strip() if isinstance(drug, str) else ""
    if not clean_drug:
        raise ValueError("Tên thuốc không được để trống")

    # Kiểm tra định dạng ngày hạn dùng trước khi thêm lô mới
    clean_date = check_date(date_text)
    lots.append([clean_code, clean_drug, clean_date])
    return clean_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    # Tạo bản sao từng lô để không làm thay đổi dữ liệu kho gốc
    copied_lots = [lot[:] for lot in lots]
    for i in range(1, len(copied_lots)):
        current_lot = copied_lots[i]
        current_key = (current_lot[2], current_lot[0])
        j = i - 1
        # Dịch các lô đứng trước lớn hơn current_key sang phải một vị trí
        while j >= 0 and (copied_lots[j][2], copied_lots[j][0]) > current_key:
            copied_lots[j + 1] = copied_lots[j]
            j -= 1
        copied_lots[j + 1] = current_lot
    return copied_lots


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if not lots:
        raise ValueError("Kho trống")

    # Tìm chỉ số lô có (hạn dùng, mã lô) nhỏ nhất theo quy tắc hết hạn trước xuất trước
    earliest_index = 0
    earliest_key = (lots[0][2], lots[0][0])
    for i in range(1, len(lots)):
        candidate_key = (lots[i][2], lots[i][0])
        if candidate_key < earliest_key:
            earliest_key = candidate_key
            earliest_index = i
    return lots.pop(earliest_index)


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today = check_date(today_text)
    # Chỉ lấy lô có hạn dùng nhỏ hơn hẳn ngày kiểm tra (hết hạn đúng ngày chưa tính)
    expired_lots = [lot for lot in lots if lot[2] < today]
    return sort_by_expiry(expired_lots)
