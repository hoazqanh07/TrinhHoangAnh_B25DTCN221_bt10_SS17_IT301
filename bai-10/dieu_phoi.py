"""Thứ tự lấy hàng cho kho Lazada theo mức ưu tiên và giờ đặt."""

LABELS = ["Hỏa tốc", "Nhanh", "Tiêu chuẩn"]


def priority_rank(label):
    """Hạng của mức ưu tiên (0 = Hỏa tốc, 1 = Nhanh, 2 = Tiêu chuẩn), không phân biệt hoa thường và khoảng trắng; sai thì -1."""
    if not isinstance(label, str):
        return -1
    normalized = label.strip().lower()
    for rank, standard in enumerate(LABELS):
        if normalized == standard.lower():
            return rank
    return -1


def time_to_minutes(text):
    """Đổi "HH:MM" (00:00 đến 23:59) ra số phút từ 0 giờ; sai dạng thì -1."""
    if not isinstance(text, str) or len(text) != 5 or text[2] != ":":
        return -1
    hour_str, minute_str = text[:2], text[3:]
    if not (hour_str.isdigit() and minute_str.isdigit()):
        return -1
    hour = int(hour_str)
    minute = int(minute_str)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour * 60 + minute
    return -1


def _insertion_sort(items):
    # Insertion sort: O(n) trên dữ liệu gần xếp xong (tối ưu cho Bẫy 5),
    # tránh O(n^2) của Selection sort và Bubble sort có cờ.
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0 and items[j][0] > current[0]:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current


def dispatch_order(orders):
    """Các dòng thứ tự lấy hàng: đơn hợp lệ đã xếp, rồi các dòng "Bỏ qua ..." theo thứ tự nhận."""
    if not orders:
        return ["Không có đơn"]
    valid = []
    skipped = []

    for code, label, time_text in orders:
        rank = priority_rank(label)
        if rank == -1:
            skipped.append(f"Bỏ qua {code}: mức ưu tiên '{label}' không hợp lệ")
            continue

        minutes = time_to_minutes(time_text)
        if minutes == -1:
            skipped.append(f"Bỏ qua {code}: giờ '{time_text}' không hợp lệ")
            continue
        key = (rank, minutes, code)
        line = f"{code} | {LABELS[rank]} | {time_text}"
        valid.append((key, line))

    _insertion_sort(valid)
    result = [line for _, line in valid]
    result.extend(skipped)
    return result


if __name__ == "__main__":
    orders = [("LZ1001", "Tiêu chuẩn", "08:05"), ("LZ1002", "Nhanh", "08:20"),
              ("LZ1003", " hỏa tốc ", "08:40"), ("LZ1004", "Nhanh", "07:55"),
              ("LZ1005", "Siêu tốc", "08:00"), ("LZ1006", "Hỏa tốc", "08:40"),
              ("LZ1007", "Nhanh", "25:10"), ("LZ0999", "Hỏa tốc", "08:40")]
    for line in dispatch_order(orders):
        print(line)
    print(dispatch_order([]))
