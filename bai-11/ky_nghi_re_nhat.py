"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt kích thước cố định."""


def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp; k > số đêm trả []; k <= 0 báo ValueError("số đêm phải lớn hơn 0")."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")
    if k > len(nightly):
        return []
    total = sum(nightly[:k])
    totals = [total]
    for i in range(k, len(nightly)):
        total += nightly[i] - nightly[i-k]  # Thêm đêm mới, bỏ đêm cũ
        totals.append(total)
    return totals


def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) của kỳ nghỉ k đêm rẻ nhất, bằng giá thì lấy ngày sớm nhất; không có kỳ nào thì None."""
    totals = window_totals(nightly, k)
    if not totals:
        return None
    day = 0
    for i in range(1, len(totals)):
        if totals[i] < totals[day]:  # Bằng giá thì giữ ngày sớm hơn
            day = i
    return day, totals[day]


def stays_within(nightly, k, budget):
    """List ngày nhận phòng (tăng dần) của các kỳ nghỉ k đêm có tổng giá không vượt budget."""
    totals = window_totals(nightly, k)
    days = []
    for i in range(len(totals)):
        if totals[i] <= budget:
            days.append(i)
    return days


def stay_report(nightly, k, budget):
    """Hai dòng báo cáo cho khách; bảng giá không đủ k đêm thì trả một dòng thông báo."""
    best = cheapest_stay(nightly, k)
    if best is None:
        return [f"{k} đêm: bảng giá chỉ có {len(nightly)} đêm"]
    days = stays_within(nightly, k, budget)
    text = ", ".join(str(day) for day in days) if days else "không có ngày nào"
    return [f"{k} đêm rẻ nhất: nhận ngày {best[0]}, tổng {best[1]}", f"Vừa ngân sách {budget}: nhận ngày {text}"]


if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
