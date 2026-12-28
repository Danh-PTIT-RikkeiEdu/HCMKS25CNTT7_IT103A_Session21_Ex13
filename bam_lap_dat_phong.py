"""Phát hiện lượt bấm "Đặt phòng" bị lặp trong k bản ghi gần nhất trên iVIVU: bảng băm nhớ vị trí gần nhất."""


def key_of(record):
    """Có sẵn. Khóa so sánh của một bản ghi (mã khách, mã phòng, ngày): bỏ khoảng trắng, đổi chữ hoa."""
    return tuple(part.strip().upper() for part in record)


def first_repeat_brute(records, k):
    """Vét cạn để đối chiếu: trả (i, j) với j nhỏ nhất sao cho có i < j, j - i <= k, cùng khóa (i lớn nhất có thể); không có thì None."""
    if k < 0:
        raise ValueError("k không được âm")
    if not records or k == 0:
        return None
    for j in range(len(records)):
        kj = key_of(records[j])
        start = j - k
        if start < 0:
            start = 0
        for i in range(j - 1, start - 1, -1):
            if key_of(records[i]) == kj:
                return (i, j)
    return None


def repeats_within(records, k):
    """Duyệt một lượt: list vị trí j (tăng dần) mà bản ghi cùng khóa gần nhất đứng trước nó cách không quá k vị trí."""
    if k < 0:
        raise ValueError("k không được âm")
    if not records:
        return []
    last_seen = {}
    res = []
    for j in range(len(records)):
        key = key_of(records[j])
        if key in last_seen and j - last_seen[key] <= k and k > 0:
            res.append(j)
        last_seen[key] = j
    return res


def first_repeat(records, k):
    """Như first_repeat_brute nhưng chỉ duyệt một lượt với từ điển: trả (vị trí gần nhất cùng khóa, j) của lượt lặp đầu tiên, hoặc None."""
    if k < 0:
        raise ValueError("k không được âm")
    if not records or k == 0:
        return None
    last_seen = {}
    for j in range(len(records)):
        key = key_of(records[j])
        if key in last_seen and j - last_seen[key] <= k:
            return (last_seen[key], j)
        last_seen[key] = j
    return None


def clean(records, k):
    """List mới gồm các bản ghi không bị coi là bấm lặp, giữ nguyên thứ tự; không đổi list records."""
    if k < 0:
        raise ValueError("k không được âm")
    if not records:
        return []
    rep_set = set(repeats_within(records, k))
    res = []
    for i in range(len(records)):
        if i not in rep_set:
            res.append(records[i])
    return res


def repeat_line(records, k):
    """Dòng tổng kết: "k = 2: 2 lượt bấm lặp ở dòng 3, 9; giữ 7/9 bản ghi" hoặc "k = 0: không có lượt bấm lặp; giữ 9/9 bản ghi"."""
    reps = repeats_within(records, k)
    total = len(records) if records else 0
    kept = total - len(reps)
    if len(reps) == 0:
        return f"k = {k}: không có lượt bấm lặp; giữ {kept}/{total} bản ghi"
    lines = []
    for i in range(len(reps)):
        lines.append(str(reps[i] + 1))
    return f"k = {k}: {len(reps)} lượt bấm lặp ở dòng {', '.join(lines)}; giữ {kept}/{total} bản ghi"


if __name__ == "__main__":
    records = [("KH07", "P204", "12/03"), ("KH11", "P101", "12/03"), ("KH07", "P204", "12/03"), ("KH20", "P305", "13/03"),
               (" kh11", "p101 ", "12/03"), ("KH07", "P204", "14/03"), ("KH20", "P305", "13/03"), ("KH07", "P204", "12/03"),
               ("KH07", "P204", "12/03")]
    for k in [2, 3, 5, 1, 0]:
        print(repeat_line(records, k))
    print(first_repeat(records, 2), first_repeat(records, 1), first_repeat(records, 0))
    print(len(clean(records, 3)), clean(records, 3)[-1])
