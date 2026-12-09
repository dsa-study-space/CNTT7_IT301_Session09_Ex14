"""Tìm đỉnh số đơn trong từng khung k phút để điều phối nhân sự kho Tiki."""


from collections import deque


def window_max_v1(orders, k):
    """List: phần tử thứ s là số đơn lớn nhất trong các phút s đến s + k - 1; k <= 0 hoặc k > len(orders) trả list rỗng.

    Ý tưởng: Duyệt từng khung độ dài k và quét toàn bộ k phần tử trong khung để tìm giá trị lớn nhất.
    Độ phức tạp: Thời gian O(n * k), bộ nhớ phụ O(1) (không tính list kết quả).
    """
    n = len(orders)
    if k <= 0 or k > n:
        return []

    result = []
    for start in range(n - k + 1):
        current_max = orders[start]
        for idx in range(start + 1, start + k):
            if orders[idx] > current_max:
                current_max = orders[idx]
        result.append(current_max)
    return result


def window_max_v2(orders, k):
    """Cùng kết quả với window_max_v1, cài theo giải pháp thứ hai.

    Ý tưởng: Dùng hàng đợi hai đầu (deque) đơn điệu giảm lưu chỉ số các ứng viên lớn nhất trong khung hiện tại.
    Độ phức tạp: Thời gian O(n), bộ nhớ phụ O(k) (không tính list kết quả).
    """
    n = len(orders)
    if k <= 0 or k > n:
        return []

    dq = deque()
    result = []
    for idx, val in enumerate(orders):
        if dq and dq[0] <= idx - k:
            dq.popleft()
        while dq and orders[dq[-1]] <= val:
            dq.pop()
        dq.append(idx)
        if idx >= k - 1:
            result.append(orders[dq[0]])
    return result


def peak_message(orders, k):
    """Thông báo cho trưởng kho, dùng giải pháp đã chọn (window_max_v2)."""
    if k <= 0:
        return "Độ dài khung phải lớn hơn 0."
    if k > len(orders):
        return f"Chưa đủ dữ liệu cho khung {k} phút."

    peaks = window_max_v2(orders, k)
    max_peak = peaks[0]
    min_peak = peaks[0]
    best_start = 0
    for start_idx, peak in enumerate(peaks):
        if peak > max_peak:
            max_peak = peak
            best_start = start_idx
        if peak < min_peak:
            min_peak = peak

    return (
        f"Khung {k} phút: đỉnh cao nhất {max_peak} đơn "
        f"(khung bắt đầu phút {best_start}), đỉnh thấp nhất {min_peak} đơn."
    )


if __name__ == "__main__":
    minutes = [12, 30, 25, 8, 41, 19, 7, 33, 33, 10]
    print(window_max_v2(minutes, 3))
    print(peak_message(minutes, 3))
    print(peak_message(minutes, 1))
    print(peak_message(minutes, 11))
    print(peak_message(minutes, 0))
    day = [(m * 37) % 211 for m in range(24 * 60 * 30)]
    print(peak_message(day, 600))
