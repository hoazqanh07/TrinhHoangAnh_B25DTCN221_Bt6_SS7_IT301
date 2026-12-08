# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Thêm giá phiên mới** | `str` (ép sang `int` trong `[1.000, 10.000.000]`) | `Đã thêm phiên <n>.` | **Bẫy 5 (nhập sai):** Nhập chữ, số thực, rỗng hoặc ngoài `[1.000, 10.000.000]` -> `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` |
| **2. Xem k phiên gần nhất** | `str` (ép sang `int` dương `k > 0`) | Dòng 1: `<giá_1>đ, ..., <giá_k>đ`<br>Dòng 2: `Trung bình <k> phiên: <tb>đ` | **Bẫy 3 (ít phiên):** `k > len(prices)` -> lấy tất cả; list rỗng -> `Danh sách giá trống.`<br>**Bẫy 5:** `k <= 0` hoặc không phải số nguyên -> `Lỗi: Số phiên phải là số nguyên dương` |
| **3. Mua bán tốt nhất** | Không nhập (dùng `prices: list[int]`) | `Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu.` | **Bẫy 1 (giảm dần) & Bẫy 3 (`len < 2`):** `Không có cách mua bán nào có lãi.`<br>**Bẫy 2 (cùng lãi):** `[5000, 3000, 3000, 6000, 6000]` -> `Mua phiên 2, bán phiên 4: lãi 3.000đ mỗi cổ phiếu.` |
| **4. Đo hiệu năng** | Không nhập (dùng `SIZES = (50000, 100000, 200000)`) | Bảng 3 cột `n`, `best_trade (ms)` kèm hệ số `(x...)`, `getsizeof list giá (byte)` | **Bẫy 4 (dữ liệu lớn):** 500.000 phiên chạy hết ~0,03–0,04 giây (`< 1 giây`). |
| **5. Thoát & Menu** | `choice: str` (`"1"`–`"5"`) | Chọn `"5"` -> `Tạm biệt!` và kết thúc | **Bẫy 5:** Nhập ngoài `"1"`–`"5"` -> `Lỗi: Chọn chức năng từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách `prices = make_prices()` gồm 10 phiên mẫu của FPT.
2. Vào vòng lặp vô hạn `while True`:
   - Gọi `show_menu()` in tiêu đề và 5 lựa chọn `1`–`5`.
   - Đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Nếu `choice == "1"`: đọc chuỗi giá, gọi `add_price(prices, raw_price)` trong khối `try...except ValueError` để in `Đã thêm phiên <n>.` hoặc `Lỗi: <thông báo>`.
   - Nếu `choice == "2"`: đọc chuỗi `k`, ép `int`, gọi `recent_average(prices, k)` trong `try...except ValueError` để in dãy `k` giá gần nhất và giá trung bình (hoặc `Lỗi: <thông báo>`).
   - Nếu `choice == "3"`: gọi `best_trade(prices)`; nếu khác `None` thì in phiên mua, phiên bán, mức lãi, ngược lại in `Không có cách mua bán nào có lãi.`.
   - Nếu `choice == "4"`: gọi `benchmark(SIZES)` và in bảng số đo thời gian (ms), tỷ lệ tăng và kích thước bộ nhớ (byte).
   - Nếu `choice == "5"`: in `Tạm biệt!` và `break` thoát vòng lặp.
   - Trường hợp khác: in `Lỗi: Chọn chức năng từ 1 đến 5.` và quay lại đầu vòng lặp (không bao giờ dừng đột ngột vì lỗi nhập liệu).

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | $\frac{n(n - 1)}{2} \approx \frac{n^2}{2}$ | $O(n^2)$ | $\approx 1,25 \times 10^{11}$ phép so sánh -> mất khoảng **6.000 – 10.000 giây** (~2–3 giờ) trong Python, không chạy xong. |
| Một lượt | $2(n - 1) \approx 2n$ | $O(n)$ | $\approx 10^6$ phép so sánh -> mất khoảng **0,03 – 0,04 giây** (30–40 ms), đạt yêu cầu dưới 1 giây. |

Chạy tay trên 10 phiên mẫu (`SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]`):

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1 | 97.500 | Phiên 1 (97.500) | 0 (`None`) |
| 2 | 98.200 | Phiên 1 (97.500) | 700 (Mua 1, bán 2) |
| 3 | 96.800 | Phiên 3 (96.800) | 700 (Mua 1, bán 2) |
| 4 | 95.400 | Phiên 4 (95.400) | 700 (Mua 1, bán 2) |
| 5 | 99.100 | Phiên 4 (95.400) | 3.700 (Mua 4, bán 5) |
| 6 | 101.300 | Phiên 4 (95.400) | 5.900 (Mua 4, bán 6) |
| 7 | 100.200 | Phiên 4 (95.400) | 5.900 (Mua 4, bán 6) |
| 8 | 102.800 | Phiên 4 (95.400) | 7.400 (Mua 4, bán 8) |
| 9 | 101.900 | Phiên 4 (95.400) | 7.400 (Mua 4, bán 8) |
| 10 | 103.500 | Phiên 4 (95.400) | **8.100 (Mua 4, bán 10)** |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.x (64-bit), Windows *(thay bằng số đo thực tế khi chạy mục 4 trên máy bạn)*

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 3.74 | 444.376 |
| 100.000 | 7.56 (x2.0) | 800.984 |
| 200.000 | 14.96 (x2.0) | 1.624.056 |

- **Nhận xét khi `n` gấp đôi:** Thời gian chạy `best_trade` tăng xấp xỉ **2,0 lần** (tuyến tính $O(n)$). Kích thước `getsizeof` tăng khoảng **1,80 – 2,03 lần** vì mỗi phần tử của `list` trên Python 64-bit là một con trỏ 8 byte ($8n$ byte) cộng thêm 56 byte header và vùng cấp phát dự phòng (over-allocation).
- **`getsizeof` có tính bộ nhớ các số bên trong không?** **Không.** `sys.getsizeof(list)` chỉ đo kích thước nông của bản thân đối tượng `list` và mảng con trỏ tham chiếu bên trong, không tính vùng nhớ heap của từng đối tượng `int` riêng lẻ (mỗi số nguyên lớn tốn thêm tối thiểu 28 byte).