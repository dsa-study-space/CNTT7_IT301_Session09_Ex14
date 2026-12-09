# Phân tích và thiết kế: đỉnh số đơn theo khung

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_max_v1(orders, k)` | `orders: list[int]`, `k: int` | `list[int]` độ dài `len(orders) - k + 1`, phần tử thứ `s` là `max(orders[s : s+k])` | `k <= 0`, `k > len(orders)`, hoặc `orders` rỗng `[]` → trả `[]`; `k = 1` → trả bản sao `orders`; `k = len(orders)` → `[max(orders)]`; dãy bằng nhau / giảm dần → trả đúng đỉnh từng khung; không sửa `orders` |
| `window_max_v2(orders, k)` | `orders: list[int]`, `k: int` | `list[int]` giống hệt `window_max_v1` | Giống hệt `window_max_v1` trên mọi bẫy |
| `peak_message(orders, k)` | `orders: list[int]`, `k: int` | `str`: `"Khung {k} phút: đỉnh cao nhất {max_peak} đơn (khung bắt đầu phút {best_start}), đỉnh thấp nhất {min_peak} đơn."` (nhiều khung cùng đỉnh cao nhất chọn khung bắt đầu sớm nhất) | `k <= 0` → `"Độ dài khung phải lớn hơn 0."`; `k > len(orders)` hoặc `orders` rỗng → `"Chưa đủ dữ liệu cho khung {k} phút."` |

## 2. Giải pháp 1: Vét cạn (duyệt từng khung)

Ý tưởng: Với mỗi vị trí bắt đầu `start` từ `0` đến `n - k`, ta quét toàn bộ `k` phần tử trong khung `[start, start + k - 1]` để tìm giá trị lớn nhất và thêm vào danh sách kết quả. Cách làm này trực tiếp, không cần cấu trúc dữ liệu phụ nhưng mỗi phần tử bị xét lại tối đa `k` lần.

Minh họa trên ví dụ ở mục 1 (`orders = [12, 30, 25, 8, 41, 19, 7, 33, 33, 10]`, `k = 3`):
- Khung 0 (`[12, 30, 25]`) → đỉnh `30`
- Khung 1 (`[30, 25, 8]`) → đỉnh `30`
- Khung 2 (`[25, 8, 41]`) → đỉnh `41`
- Khung 3 (`[8, 41, 19]`) → đỉnh `41`
- Khung 4 (`[41, 19, 7]`) → đỉnh `41`
- Khung 5 (`[19, 7, 33]`) → đỉnh `33`
- Khung 6 (`[7, 33, 33]`) → đỉnh `33`
- Khung 7 (`[33, 33, 10]`) → đỉnh `33`

Mã giả:
```text
hàm window_max_v1(orders, k):
    n = độ_dài(orders)
    nếu k <= 0 hoặc k > n: trả về []
    result = []
    với start từ 0 đến n - k:
        current_max = orders[start]
        với idx từ start + 1 đến start + k - 1:
            nếu orders[idx] > current_max:
                current_max = orders[idx]
        thêm current_max vào result
    trả về result
```

## 3. Giải pháp 2: Hàng đợi hai đầu đơn điệu giảm (Monotonic Deque)

Ý tưởng: Dùng `deque` lưu **chỉ số** các phút sao cho giá trị tương ứng trong `orders` luôn giảm dần từ đầu đến cuối hàng đợi. Ở mỗi phút `idx`, ta loại bỏ chỉ số ở đầu nếu đã trượt ra khỏi khung (`<= idx - k`), loại bỏ các chỉ số ở cuối có giá trị `<= orders[idx]` (vì không bao giờ thắng được `orders[idx]`), rồi thêm `idx` vào cuối; khi `idx >= k - 1`, phần tử ở đầu `deque` chính là đỉnh của khung hiện tại.

Minh họa trên ví dụ ở mục 1 (`k = 3`):
- Phút 0 (`12`): `dq = [0]`
- Phút 1 (`30`): `30 >= 12` nên loại `0`, `dq = [1]`
- Phút 2 (`25`): `25 < 30`, `dq = [1, 2]` → đỉnh khung 0: `orders[1] = 30`
- Phút 3 (`8`): `8 < 25`, `dq = [1, 2, 3]` → đỉnh khung 1: `orders[1] = 30`
- Phút 4 (`41`): loại `1` (ra khỏi khung `<= 4 - 3 = 1`), loại `3, 2` vì `<= 41`, `dq = [4]` → đỉnh khung 2: `41`
- ... Tiếp tục tương tự, mỗi phần tử vào và ra `deque` tối đa 1 lần.

Mã giả:
```text
hàm window_max_v2(orders, k):
    n = độ_dài(orders)
    nếu k <= 0 hoặc k > n: trả về []
    dq = deque rỗng
    result = []
    với idx, val trong enumerate(orders):
        nếu dq không rỗng và dq[0] <= idx - k:
            dq.popleft()
        trong khi dq không rỗng và orders[dq[-1]] <= val:
            dq.pop()
        dq.append(idx)
        nếu idx >= k - 1:
            thêm orders[dq[0]] vào result
    trả về result
```

## 4. Đo thời gian và số thao tác

Đo trên `n = 43.200` phút (`day = [(m * 37) % 211 for m in range(43200)]`) bằng `timeit` (1 lần chạy) và đếm số phép so sánh giá trị:

| Kích thước (`k`) | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| `k = 60` | `0.071288` | `0.008028` | `2.545.319` | `85.569` |
| `k = 300` | `0.347539` | `0.008310` | `12.827.399` | `86.181` |
| `k = 600` | `0.866727` | `0.010312` | `25.517.999` | `86.181` |

Phiên bản Python và máy đo: Python `3.11.9` (AMD64, Intel64 Family 6 Model 154 Stepping 4, GenuineIntel).

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(n \cdot k)$ | $O(n)$ |
| Bộ nhớ phụ (Big-O) | $O(1)$ | $O(k)$ |
| Kết quả đo (`n=43.200, k=600`) | `0.866727s` (~25,5 triệu phép so sánh) | `0.010312s` (~86 nghìn phép so sánh, nhanh hơn ~84 lần) |
| Dễ đọc, dễ bảo trì | Rất đơn giản, dễ hiểu ngay | Trung bình, cần nắm ý tưởng deque đơn điệu |
| Phù hợp với bối cảnh | Kém khi `k` lớn (600 phút) hoặc dữ liệu dài | Rất phù hợp, thời gian chạy gần như không đổi theo `k` |

Giải pháp được chọn và lý do: Chọn **Giải pháp 2 (`window_max_v2`)** cho `peak_message`. Dựa trên bảng so sánh, Giải pháp 2 đạt độ phức tạp $O(n)$, thời gian đo thực tế với `n = 43.200, k = 600` chỉ ~`0.01s` (dưới ngưỡng 2 giây rất xa và nhanh hơn ~84 lần so với Giải pháp 1), đồng thời bộ nhớ phụ $O(k)$ với `k = 600` là hoàn toàn không đáng kể.

## 6. Chạy tay

Dãy đầu vào: `[12, 30, 25, 8, 41, 19, 7, 33, 33, 10]`, `k = 3`.

| Phút | Giải pháp 1 (đỉnh khung kết thúc tại phút này / số so sánh) | Giải pháp 2 (`deque` dạng `chỉ_số(giá_trị)` sau phút này) |
|---|---|---|
| 0 (`12`) | Chưa đủ khung | `[0(12)]` |
| 1 (`30`) | Chưa đủ khung | `[1(30)]` (loại `0(12)`) |
| 2 (`25`) | Khung `[12, 30, 25]` → đỉnh `30` (2 so sánh) | `[1(30), 2(25)]` → đỉnh `30` |
| 3 (`8`) | Khung `[30, 25, 8]` → đỉnh `30` (2 so sánh) | `[1(30), 2(25), 3(8)]` → đỉnh `30` |
| 4 (`41`) | Khung `[25, 8, 41]` → đỉnh `41` (2 so sánh) | `[4(41)]` (loại `1` hết hạn, loại `3, 2`) → đỉnh `41` |
| 5 (`19`) | Khung `[8, 41, 19]` → đỉnh `41` (2 so sánh) | `[4(41), 5(19)]` → đỉnh `41` |
| 6 (`7`) | Khung `[41, 19, 7]` → đỉnh `41` (2 so sánh) | `[4(41), 5(19), 6(7)]` → đỉnh `41` |
| 7 (`33`) | Khung `[19, 7, 33]` → đỉnh `33` (2 so sánh) | `[7(33)]` (loại `4` hết hạn, loại `6, 5`) → đỉnh `33` |
| 8 (`33`) | Khung `[7, 33, 33]` → đỉnh `33` (2 so sánh) | `[8(33)]` (loại `7(33)` vì `<= 33`) → đỉnh `33` |
| 9 (`10`) | Khung `[33, 33, 10]` → đỉnh `33` (2 so sánh) | `[8(33), 9(10)]` → đỉnh `33` |

Số phép so sánh: giải pháp 1 là `16` phép so sánh (`8 khung × 2`), giải pháp 2 là `13` phép so sánh giá trị trong vòng `while`.
