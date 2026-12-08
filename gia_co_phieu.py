"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên ứng dụng SSI iBoard (dùng để học phân tích dữ liệu, không phải khuyến nghị đầu tư).

Giá đóng cửa các phiên lưu trong list số nguyên (đồng), phiên cũ trước, phiên mới sau; phiên đánh số từ 1.
"""
import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm giá phiên mới vào cuối, trả về số phiên. Giá phải là số nguyên từ 1.000 đến 10.000.000, sai báo
    ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")."""
    error_msg = "Giá phải là số nguyên từ 1.000 đến 10.000.000"

    if isinstance(text, bool):
        raise ValueError(error_msg)

    if isinstance(text, int):
        price = text
    elif isinstance(text, str):
        cleaned = text.strip()
        try:
            price = int(cleaned)
        except ValueError as exc:
            raise ValueError(error_msg) from exc
    else:
        raise ValueError(error_msg)

    if price < 1000 or price > 10_000_000:
        raise ValueError(error_msg)

    prices.append(price)
    return len(prices)


def recent_average(prices, k):
    """(list k giá gần nhất theo thứ tự phiên, giá trung bình làm tròn xuống); k lớn hơn số phiên thì lấy tất cả; rỗng trả ([], None)."""
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")

    if not prices:
        return ([], None)

    recent_list = prices[-k:]
    avg_price = sum(recent_list) // len(recent_list)
    return (recent_list, avg_price)


def best_trade(prices):
    """Mua một lần rồi bán ở một phiên SAU đó: bộ (phiên mua, phiên bán, lãi) với lãi lớn nhất (phiên đánh số từ 1).
    Nhiều cách cùng lãi thì chọn phiên bán sớm nhất, rồi phiên mua sớm nhất. Không có cách nào lãi (> 0) trả None.
    Một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices) < 2:
        return None

    min_price = prices[0]
    min_session = 1

    best_profit = 0
    best_buy = -1
    best_sell = -1

    for idx in range(1, len(prices)):
        current_price = prices[idx]
        current_session = idx + 1
        profit = current_price - min_price

        # Dùng '>' (không dùng '>=') để ưu tiên phiên bán sớm nhất khi bằng lãi
        if profit > best_profit:
            best_profit = profit
            best_buy = min_session
            best_sell = current_session

        # Dùng '<' (không dùng '<=') để giữ phiên mua sớm nhất nếu đáy lặp lại
        if current_price < min_price:
            min_price = current_price
            min_session = current_session

    if best_profit <= 0:
        return None
    return (best_buy, best_sell, best_profit)


def benchmark(sizes, number=5):
    """Với từng n trong sizes, trên make_big_prices(n): đo bằng timeit một lần best_trade (ms) và lấy sys.getsizeof của list giá.
    Trả về list bộ (n, ms, byte)."""
    results = []
    for n in sizes:
        sample_prices = make_big_prices(n)
        size_bytes = sys.getsizeof(sample_prices)
        total_seconds = timeit.timeit(lambda: best_trade(sample_prices), number=number)
        avg_ms = (total_seconds / number) * 1000
        results.append((n, avg_ms, size_bytes))
    return results