# Phân tích và thiết kế: lọc lượt bấm lặp khi đặt phòng

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| first_repeat_brute | records (list), k (int) | Cặp (i, j) đầu tiên thỏa j - i <= k | Rỗng hoặc k = 0 trả None; k âm báo ValueError(k không được âm) |
| first_repeat | records (list), k (int) | Giống first_repeat_brute bằng từ điển | Rỗng hoặc k = 0 trả None; k âm báo ValueError(k không được âm) |
| repeats_within | records (list), k (int) | List vị trí j là bấm lặp (tăng dần) | Rỗng hoặc k = 0 trả []; k âm báo ValueError(k không được âm) |
| clean | records (list), k (int) | List mới gồm các bản ghi không bấm lặp | Rỗng trả []; k âm báo ValueError; không sửa records gốc |

## 2. Giải pháp 1: vét cạn (các bước, chạy tay k = 2)

Các bước:
- B1: Nếu k < 0 báo lỗi; nếu records rỗng hoặc k = 0 trả None.
- B2: Duyệt j từ 0 đến len(records) - 1.
- B3: Với mỗi j, duyệt ngược i từ j - 1 về max(0, j - k), so key_of(records[i]) == key_of(records[j]); nếu khớp trả ngay (i, j).
- B4: Hết vòng lặp trả None.

Chạy tay k = 2:
- j = 0 (KH07, P204, 12/03): không có i trước đó.
- j = 1 (KH11, P101, 12/03): xét i = 0, khác khóa.
- j = 2 (KH07, P204, 12/03): xét i = 1 (khác), xét i = 0 (trùng, 2 - 0 = 2 <= 2) -> dừng và trả (0, 2).

## 3. Giải pháp 2: từ điển khóa → vị trí gần nhất (các bước, chạy tay k = 2)

Các bước:
- B1: Nếu k < 0 báo lỗi; nếu records rỗng trả [] (hoặc None với first_repeat).
- B2: Khởi tạo từ điển rỗng last_seen.
- B3: Duyệt j từ 0 đến len(records) - 1, chuẩn hóa khóa = key_of(records[j]).
- B4: Nếu khóa đã có trong last_seen và j - last_seen[khóa] <= k (với k > 0) thì ghi nhận lặp.
- B5: Luôn gán last_seen[khóa] = j rồi sang j + 1.

| j | Khóa | last_seen[khóa] trước khi xét | j - vị trí | Bấm lặp? |
|---|---|---|---|---|
| 0 | (KH07, P204, 12/03) | Không có | - | Không |
| 1 | (KH11, P101, 12/03) | Không có | - | Không |
| 2 | (KH07, P204, 12/03) | 0 | 2 | Có (dòng 3) |
| 3 | (KH20, P305, 13/03) | Không có | - | Không |
| 4 | (KH11, P101, 12/03) | 1 | 3 | Không |
| 5 | (KH07, P204, 14/03) | Không có | - | Không |
| 6 | (KH20, P305, 13/03) | 3 | 3 | Không |
| 7 | (KH07, P204, 12/03) | 2 | 5 | Không |
| 8 | (KH07, P204, 12/03) | 7 | 1 | Có (dòng 9) |

## 4. Phần việc lặp thừa; vì sao luôn cập nhật vị trí

- Phần việc lặp thừa của vét cạn: ở mỗi vị trí j, vét cạn lại đi quét tối đa k bản ghi phía trước dù trước đó đã đi qua rồi. Chỉ cần dùng từ điển nhớ vị trí xuất hiện gần nhất của mỗi khóa là tra được ngay trong O(1).
- Vì sao luôn cập nhật vị trí kể cả khi bị coi là bấm lặp: nếu giữ vị trí cũ thì lần bấm tiếp theo sẽ bị tính khoảng cách theo lần xa hơn, dẫn đến bỏ sót bấm lặp (ví dụ khóa xuất hiện ở 0, 5, 7 với k = 3: bản ghi 7 cách bản ghi 5 có 2 vị trí nên phải tính là bấm lặp).

## 5. Bảng so sánh

| Tiêu chí | Vét cạn | Từ điển |
|---|---|---|
| Thời gian | O(n * k) | O(n) |
| Bộ nhớ phụ | O(1) | O(n) để lưu từ điển khóa |
| Dễ đọc | Rất đơn giản | Ngắn gọn, dễ hiểu |
| Dễ kiểm thử | Rất dễ dùng làm bản chuẩn đối chiếu | Dễ đối chiếu với vét cạn |
| Phù hợp 200.000 bản ghi | Không (tốn hàng chục tỷ phép so) | Rất phù hợp, chạy dưới 2 giây |

Ước lượng vét cạn với n = 200.000, k = 150.000: số phép so sánh khoảng 200.000 * 150.000 = 30 tỷ phép (hoặc khoảng 18 tỷ khi tính cả phần đầu), quá chậm.
Lựa chọn và lý do: dùng từ điển cho hệ thống chạy thật để đạt O(n); giữ vét cạn để kiểm thử chéo các bộ dữ liệu nhỏ.

## 6. Bộ dữ liệu thử

| Đầu vào | Mong đợi | Vét cạn | Từ điển |
|---|---|---|---|
| RECORDS, k = 2 | (0, 2) | (0, 2) | (0, 2) |
| Bẫy 1: vị trí 0, 5, 7 cùng khóa, k = 3 | (5, 7) | (5, 7) | (5, 7) |
| Bẫy 2: [(KH07, P204, 12/03), (KH07, P204, 14/03)], k = 5 | None | None | None |
| Bẫy 3: [], k = 3 | None | None | None |
| Bẫy 3: RECORDS, k = 0 | None | None | None |
| Bẫy 3: RECORDS, k = -1 | ValueError(k không được âm) | ValueError(k không được âm) | ValueError(k không được âm) |

Nguồn đã đọc:
1. Google AI
