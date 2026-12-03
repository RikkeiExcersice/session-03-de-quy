# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n: int`, `k: int` | `int` — số nguyên dương $C(n, k)$ (ví dụ `C(5, 2) = 10`) | Bẫy 1 (`k == 0` hoặc `k == n`): `1`. Bẫy 2 (`k < 0` hoặc `k > n`): `0`. Bẫy 4: số nguyên lớn chính xác (`int`). |
| `choose_count_v2(n, k)` | `n: int`, `k: int` | `int` — số nguyên dương $C(n, k)$ (cùng kết quả với `v1`) | Bẫy 1 (`k == 0` hoặc `k == n`): `1`. Bẫy 2 (`k < 0` hoặc `k > n`): `0`. Bẫy 4 & 5: số nguyên lớn chính xác, chạy dưới 2 giây với `n=300, k=150`, không `RecursionError`. |
| `prize_message(n, k)` | `n: int`, `k: int` | `str` — `"Có {count} cách chọn {k} ô trong {n} ô."` | Bẫy 1 (`k == n`): `"Có 1 cách chọn {k} ô trong {n} ô."`. Bẫy 2 (`k > n`, `k > 0`, `n > 0`): `"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."`. Bẫy 3 (`n <= 0` hoặc `k <= 0`): `"Dữ liệu trò chơi không hợp lệ."`. Bẫy 4 & 5: tính chính xác và trả về trong 2 giây. |

## 2. Giải pháp 1: Đệ quy thuần theo công thức Pascal (`choose_count_v1`)

**Ý tưởng:**
Áp dụng công thức Pascal: xét hộp cuối cùng, hoặc chọn nó (còn phải chọn $k - 1$ hộp trong $n - 1$ hộp còn lại), hoặc không chọn nó (chọn $k$ hộp trong $n - 1$ hộp còn lại). Tổng hai trường hợp cho ra $C(n, k) = C(n - 1, k - 1) + C(n - 1, k)$.

**Minh họa trên ví dụ ở mục 1 (`n = 5, k = 2`):**
$C(5, 2) = C(4, 1) + C(4, 2) = (C(3, 0) + C(3, 1)) + (C(3, 1) + C(3, 2)) = 4 + 6 = 10$.

**Mã giả:**
```text
FUNCTION choose_count_v1(n, k):
    IF k < 0 OR k > n:
        RETURN 0
    IF k == 0 OR k == n:
        RETURN 1
    RETURN choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)
```

**Ba câu hỏi kiểm tra (Lesson 01) & độ sâu call stack:**
1. *Trường hợp cơ sở (Base case):* `k < 0` hoặc `k > n` trả về `0`; `k == 0` hoặc `k == n` trả về `1`.
2. *Bước đệ quy (Recursive step):* Gọi `choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)`.
3. *Điều kiện dừng (Termination):* Mỗi lần gọi đệ quy đều giảm `n` đi `1` nên chắc chắn tiến về `n == k` hoặc `k == 0`.
- *Độ sâu call stack lớn nhất:* `n` (ví dụ `n = 40` sâu 40, `n = 300` sâu 300).

## 3. Giải pháp 2: Vòng lặp nhân tích lũy kết hợp đối xứng (`choose_count_v2`)

**Ý tưởng:**
Sử dụng tính chất đối xứng $C(n, k) = C(n, n - k)$ để giảm số bước lặp xuống $k' = \min(k, n - k)$. Sau đó tính trực tiếp $C(n, k') = \prod_{i=1}^{k'} \frac{n - k' + i}{i}$ bằng vòng lặp từ $1$ đến $k'$, luôn nhân trước rồi chia nguyên (`// i`) vì tích của $i$ số nguyên liên tiếp luôn chia hết cho $i$, đảm bảo không dùng số thực và không tràn số.

**Minh họa trên ví dụ ở mục 1 (`n = 5, k = 2`):**
$k' = \min(2, 5 - 2) = 2$.
- Khởi tạo `result = 1`.
- `i = 1`: `result = 1 * (5 - 2 + 1) // 1 = 4`.
- `i = 2`: `result = 4 * (5 - 2 + 2) // 2 = 20 // 2 = 10`.
Kết quả: `10`.

**Mã giả:**
```text
FUNCTION choose_count_v2(n, k):
    IF k < 0 OR k > n:
        RETURN 0
    k = MIN(k, n - k)
    result = 1
    FOR i FROM 1 TO k:
        result = result * (n - k + i) // i
    RETURN result
```

*Lưu ý:* Giải pháp này dùng vòng lặp thuần, không đệ quy nên không có call stack đệ quy (độ sâu call stack = `1`).

## 4. Đo thời gian và số lời gọi

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lần lặp GP2 |
|---|---|---|---|---|
| `n = 16, k = 8` | 0.002926 | 0.00000153 | 25,739 | 8 |
| `n = 18, k = 9` | 0.011071 | 0.00000148 | 97,239 | 9 |
| `n = 20, k = 10` | 0.043825 | 0.00000186 | 369,511 | 10 |
| `n = 22, k = 11` | 0.162159 | 0.00000169 | 1,410,863 | 11 |

**Phiên bản Python và máy đo:**
- Python: `3.11.3`
- Hệ điều hành & CPU: `Windows-10-10.0.26300-SP0`, `AMD64 Family 25 Model 117 Stepping 2, AuthenticAMD`

## 5. So sánh

| Tiêu chí | Giải pháp 1 (Đệ quy Pascal) | Giải pháp 2 (Nhân tích lũy) |
|---|---|---|
| Thời gian (Big-O) | $O(2^n)$ | $O(\min(k, n - k))$ |
| Bộ nhớ phụ, kể cả call stack (Big-O) | $O(n)$ | $O(1)$ |
| Kết quả đo | Tăng theo hàm mũ (~4 lần mỗi khi `n` tăng 2); `n=22` mất 0.162s với 1.41 triệu lời gọi | Gần như tức thì (~1.6 microgiây) cho mọi `n` từ 16 đến 22 |
| Dễ đọc, dễ bảo trì | Rất ngắn gọn, bám sát định nghĩa toán học | Ngắn gọn, rõ ràng, dễ hiểu |
| Phù hợp với bối cảnh | Không phù hợp: treo màn hình với `n=40, k=20` và `n=300, k=150` | Rất phù hợp: chạy dưới 2 giây với `n=300, k=150`, không `RecursionError`, không dùng số thực hay `math` |

**Giải pháp được chọn và lý do:**
Chọn **Giải pháp 2 (`choose_count_v2`)** cho `prize_message`. Lý do: Giải pháp 2 đạt độ phức tạp thời gian tuyến tính $O(\min(k, n - k))$ và bộ nhớ $O(1)$, xử lý `n=300, k=150` chỉ với 150 phép nhân/chia nguyên trong vài microgiây (đáp ứng yêu cầu dưới 2 giây), không phụ thuộc `math.comb`/`math.factorial`, không dùng số thực và không bao giờ gặp `RecursionError`.

## 6. Chạy tay (`n = 5, k = 2`)

| Bước | Giải pháp 1 (Cây lời gọi đệ quy) | Giải pháp 2 (Vòng lặp nhân tích lũy) |
|---|---|---|
| 1 | Gọi `C(5, 2)` -> tách thành `C(4, 1) + C(4, 2)` | `k = min(2, 5 - 2) = 2`, `result = 1` |
| 2 | `C(4, 1)` -> `C(3, 0) + C(3, 1)` | `i = 1`: `result = 1 * (5 - 2 + 1) // 1 = 4` |
| 3 | `C(3, 0) = 1`; `C(3, 1)` -> `C(2, 0) + C(2, 1)` | `i = 2`: `result = 4 * (5 - 2 + 2) // 2 = 10` |
| 4 | `C(2, 0) = 1`; `C(2, 1)` -> `C(1, 0) + C(1, 1) = 1 + 1 = 2` | Kết thúc vòng lặp, trả về `10` |
| 5 | `C(4, 2)` -> `C(3, 1) [lặp] + C(3, 2)` | — |
| 6 | `C(3, 1) [lặp]` tính lại từ đầu (= 3); `C(3, 2)` -> `C(2, 1) [lặp] + C(2, 2) = 2 + 1 = 3` | — |
| 7 | Trả về `C(5, 2) = (1 + 3) + (3 + 3) = 10` | — |

**Bài toán con bị tính lặp lại; tổng số lời gọi:**
- Trong Giải pháp 1 với `n = 5, k = 2`: các bài toán con bị tính lặp lại gồm `C(3, 1)` (2 lần), `C(2, 1)` (3 lần), `C(2, 0)` (2 lần), `C(1, 0)` (3 lần), `C(1, 1)` (3 lần). Tổng số lời gọi hàm là **19 lời gọi**.
- Trong Giải pháp 2 với `n = 5, k = 2`: không có bài toán con nào bị tính lặp lại; vòng lặp chạy đúng **2 lần**.
