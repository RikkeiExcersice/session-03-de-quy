# Phân Tích và Thiết Kế Giải Pháp — Tra Cứu Giao Dịch MoMo

## 1. Phân tích Input / Output

### 1.1. `find_transaction(codes, target, index=0)`
- **Input:**
  - `codes` (`list[str]`): danh sách mã giao dịch theo thứ tự thời gian.
  - `target` (`str`): mã giao dịch cần tìm.
  - `index` (`int`, mặc định `0`): vị trí bắt đầu xét trong `codes`.
- **Output (`int`):**
  - Trường hợp thường: chỉ số (bắt đầu từ `0`) của phần tử đầu tiên từ `index` trở đi có `normalize(codes[i]) == normalize(target)`. Nếu không tìm thấy trả về `-1`.
  - Bẫy 1 (viết thường, thừa khoảng trắng): chuẩn hóa cả `codes[index]` và `target` trước khi so sánh nên vẫn trả về đúng chỉ số `0..n-1`.
  - Bẫy 2 (mã trùng): dừng và trả về ngay khi gặp phần tử khớp đầu tiên (chỉ số nhỏ nhất).
  - Bẫy 3 (danh sách rỗng `[]`): `index >= len(codes)` ngay từ đầu (`0 >= 0`), trả về `-1`.
  - Bẫy 4 (mã cần tìm trống `"   "`): nếu trong `codes` không có chuỗi rỗng/khoảng trắng, duyệt hết và trả về `-1` (việc chặn mã trống được xử lý ở `search_message`).
  - Bẫy 5 (danh sách dài 600 phần tử): tìm thấy ở dòng cuối trả về `599`.

### 1.2. `count_matches(codes, target, index=0)`
- **Input:**
  - `codes` (`list[str]`): danh sách mã giao dịch.
  - `target` (`str`): mã giao dịch cần đếm.
  - `index` (`int`, mặc định `0`): vị trí bắt đầu đếm.
- **Output (`int`):**
  - Trường hợp thường: tổng số phần tử từ `index` trở đi có `normalize(codes[i]) == normalize(target)`.
  - Bẫy 1 (viết thường, thừa khoảng trắng): đếm chính xác nhờ chuẩn hóa cả hai vế.
  - Bẫy 2 (mã trùng): đếm đủ tất cả các lần xuất hiện (ví dụ `2`).
  - Bẫy 3 (danh sách rỗng `[]`): trả về `0`.
  - Bẫy 5 (danh sách dài 600 phần tử): duyệt hết 600 phần tử và trả về đúng số lần xuất hiện.

### 1.3. `search_message(codes, target)`
- **Input:**
  - `codes` (`list[str]`): danh sách mã giao dịch.
  - `target` (`str`): mã giao dịch nhân viên nhập.
- **Output (`str`):**
  - Trường hợp thường (tìm thấy 1 lần): `"Tìm thấy <MÃ_CHUẨN_HÓA> ở dòng <vị_trí + 1>."`
  - Trường hợp không tìm thấy: `"Không tìm thấy giao dịch <MÃ_CHUẨN_HÓA>."`
  - Bẫy 1 (viết thường, thừa khoảng trắng): chuẩn hóa `target` trước khi in thông báo.
  - Bẫy 2 (mã trùng, `count > 1`): `"Tìm thấy <MÃ_CHUẨN_HÓA> ở dòng <vị_trí + 1> (mã xuất hiện <count> lần, cần kiểm tra trùng)."`
  - Bẫy 3 (danh sách rỗng): `"Không tìm thấy giao dịch <MÃ_CHUẨN_HÓA>."`
  - Bẫy 4 (mã trống sau khi `normalize(target)` là `""`): `"Mã giao dịch trống, vui lòng nhập lại."`
  - Bẫy 5 (danh sách dài 600 phần tử): trả về thông báo bình thường với dòng `600`.

---

## 2. Ba câu hỏi kiểm tra đệ quy (Lesson 01)

### 2.1. `find_transaction(codes, target, index=0)`
1. **Trường hợp cơ sở (Base case):**
   - `index >= len(codes)` → trả về `-1` (đã duyệt hết danh sách mà không thấy).
   - `normalize(codes[index]) == normalize(target)` → trả về `index` (tìm thấy phần tử khớp đầu tiên).
2. **Phần ghép từ kết quả nhỏ hơn:**
   - Không cần biến đổi kết quả trả về: trả về trực tiếp kết quả của bài toán con `find_transaction(codes, target, index + 1)`.
3. **Tiến về cơ sở như thế nào:**
   - Mỗi lần gọi tăng `index` lên `1` (`index + 1`), nên `len(codes) - index` giảm đi `1` cho đến khi chạm `len(codes)` hoặc tìm thấy phần tử khớp.

### 2.2. `count_matches(codes, target, index=0)`
1. **Trường hợp cơ sở (Base case):**
   - `index >= len(codes)` → trả về `0` (không còn phần tử nào để đếm).
2. **Phần ghép từ kết quả nhỏ hơn:**
   - Lấy `1` (nếu `normalize(codes[index]) == normalize(target)`) hoặc `0` (nếu không khớp), cộng với kết quả của bài toán con `count_matches(codes, target, index + 1)`.
3. **Tiến về cơ sở như thế nào:**
   - Mỗi lần gọi tăng `index` lên `1`, thu hẹp phần danh sách chưa xét cho đến khi `index == len(codes)`.

---

## 3. Thiết kế giải pháp: So sánh `codes[1:]` và truyền `index`

| Tiêu chí | Cắt list `codes[1:]` | Truyền vị trí `index` |
| :--- | :--- | :--- |
| **Cách hoạt động** | Mỗi lần gọi tạo một list mới bỏ phần tử đầu. | Giữ nguyên list gốc, chỉ tăng biến nguyên `index`. |
| **Số phần tử sao chép với `n` giao dịch** | $\frac{n(n - 1)}{2}$ phần tử (lần 1 sao chép $n-1$, lần 2 sao chép $n-2$, ..., lần cuối $0$). Với $n = 600$, sao chép $\approx 179.700$ phần tử. | **$0$ phần tử** (không tạo list mới). |
| **Bộ nhớ phụ (ngoài call stack)** | $O(n^2)$ | $O(1)$ |
| **Độ phức tạp thời gian** | $O(n^2)$ | $O(n)$ |
| **Tuân thủ ràng buộc bộ nhớ đệm** | Vi phạm (tạo bản sao liên tục). | Đạt (chỉ đọc trực tiếp list gốc). |

---

## 4. Chạy tay `find_transaction(["A", "B", "C"], "C")`

1. Gọi `find_transaction(codes, "C", index=0)`:
   - `codes[0]` là `"A" != "C"` → gọi `find_transaction(codes, "C", index=1)`
2. Gọi `find_transaction(codes, "C", index=1)`:
   - `codes[1]` là `"B" != "C"` → gọi `find_transaction(codes, "C", index=2)`
3. Gọi `find_transaction(codes, "C", index=2)`:
   - `codes[2]` là `"C" == "C"` → **trả về `2`**
4. Quay lên `index=1`: nhận `2`, **trả về `2`**.
5. Quay lên `index=0`: nhận `2`, **trả về `2`**.

---

## 5. Call stack ở dòng 600 và giới hạn 5.000 giao dịch (Lesson 03)

### 5.1. Call stack lúc sâu nhất khi tìm mã ở dòng 600 (`index = 599`)
Có 600 khung gọi (stack frames) xếp chồng lên nhau từ `index=0` đến `index=599`:

```text
[Đỉnh stack] find_transaction(codes, target, index=599)  --> khớp, trả về 599
             find_transaction(codes, target, index=598)  --> chờ kết quả
             ...
             find_transaction(codes, target, index=1)    --> chờ kết quả
[Đáy stack]  find_transaction(codes, target, index=0)    --> chờ kết quả
```

Mặc định giới hạn độ sâu đệ quy của Python (`sys.getrecursionlimit()`) là `1000`, nên 600 lời gọi vẫn chạy an toàn không bị `RecursionError`.

### 5.2. Nếu khách có 5.000 giao dịch thì chuyện gì xảy ra?
- Khi tìm mã ở cuối danh sách (hoặc không tìm thấy), hàm đệ quy cần tạo **5.000 stack frames**, vượt quá giới hạn mặc định `1000` của Python → chương trình ném ngoại lệ `RecursionError: maximum recursion depth exceeded`.
- **Đề xuất cách xử lý:**
  - **Cách tốt nhất (khuyến nghị):** Chuyển sang dùng vòng lặp (`for` / `enumerate`) để duyệt tuần tự với bộ nhớ phụ $O(1)$, không tốn call stack và không bao giờ bị `RecursionError`.
  - **Cách tạm thời (nếu bắt buộc giữ đệ quy):** Tăng giới hạn bằng `sys.setrecursionlimit(...)` (ví dụ `6000`), nhưng cần cẩn thận vì có thể gây tràn bộ nhớ stack của hệ điều hành nếu dữ liệu quá lớn.

---

## 6. Bộ dữ liệu thử

| STT | Đầu vào `(codes, target)` | Bẫy phủ | Kết quả mong đợi | Kết quả chạy thật |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `(["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"], "MM2403")` | Thường | `Tìm thấy MM2403 ở dòng 3.` | `Tìm thấy MM2403 ở dòng 3.` |
| 2 | `(["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"], "mm2405 ")` | Bẫy 1 (chữ thường, thừa khoảng trắng) | `Tìm thấy MM2405 ở dòng 5.` | `Tìm thấy MM2405 ở dòng 5.` |
| 3 | `(["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"], "MM2402")` | Bẫy 2 (mã trùng) | `Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).` | `Tìm thấy MM2402 ở dòng 2 (mã xuất hiện 2 lần, cần kiểm tra trùng).` |
| 4 | `(["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"], "MM9999")` | Không tìm thấy | `Không tìm thấy giao dịch MM9999.` | `Không tìm thấy giao dịch MM9999.` |
| 5 | `([], "MM2401")` | Bẫy 3 (danh sách rỗng) | `Không tìm thấy giao dịch MM2401.` | `Không tìm thấy giao dịch MM2401.` |
| 6 | `(["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"], "   ")` | Bẫy 4 (mã cần tìm trống) | `Mã giao dịch trống, vui lòng nhập lại.` | `Mã giao dịch trống, vui lòng nhập lại.` |
| 7 | `(["MM00000", ..., "MM00599"], "MM00599")` | Bẫy 5 (600 giao dịch) | `Tìm thấy MM00599 ở dòng 600.` | `find_transaction` trả về `599`, `kiem_tra.py` ĐẠT mục `600 giao dịch`. |

---

## 7. Độ phức tạp thuật toán

Gọi $n$ là số giao dịch trong `codes`:

| Hàm | Thời gian (Time) | Bộ nhớ phụ (Auxiliary Space, gồm call stack) |
| :--- | :--- | :--- |
| `find_transaction` | $O(n)$ (tốt nhất $O(1)$ nếu thấy ở đầu, xấu nhất $O(n)$) | $O(n)$ (tối đa $n$ stack frames) |
| `count_matches` | $O(n)$ (luôn duyệt hết cả danh sách) | $O(n)$ ($n + 1$ stack frames) |
| `search_message` | $O(n)$ | $O(n)$ |

**Tổng số lời gọi đệ quy trong `search_message`:**
- Nếu mã trống: `0` lời gọi.
- Nếu không tìm thấy: `find_transaction` gọi $n + 1$ lần (từ `index=0` đến `index=n`), không gọi `count_matches` → tổng **$n + 1$** lời gọi.
- Nếu tìm thấy ở vị trí $k$ ($0 \le k < n$): `find_transaction` gọi $k + 1$ lần, `count_matches` gọi $n + 1$ lần → tổng **$k + n + 2$** lời gọi (tối đa $2n + 1$ lần khi mã ở cuối danh sách).
