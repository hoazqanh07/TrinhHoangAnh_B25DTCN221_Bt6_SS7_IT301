"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            raw_price = input("Giá đóng cửa (đồng): ")
            try:
                session_count = add_price(prices, raw_price)
                print(f"Đã thêm phiên {session_count}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "2":
            raw_k = input("Số phiên: ").strip()
            try:
                try:
                    k = int(raw_k)
                except ValueError as exc:
                    raise ValueError("Số phiên phải là số nguyên dương") from exc

                recent_list, avg_price = recent_average(prices, k)
                if avg_price is None:
                    print("Danh sách giá trống.")
                else:
                    print(", ".join(money(p) for p in recent_list))
                    print(f"Trung bình {len(recent_list)} phiên: {money(avg_price)}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            result = best_trade(prices)
            if result is None:
                print("Không có cách mua bán nào có lãi.")
            else:
                buy_session, sell_session, profit = result
                print(f"Mua phiên {buy_session}, bán phiên {sell_session}: lãi {money(profit)} mỗi cổ phiếu.")

        elif choice == "4":
            rows = benchmark(SIZES)
            print("n | best_trade (ms) | getsizeof list giá (byte)")
            prev_ms = None
            for n, ms, size_bytes in rows:
                if prev_ms is None:
                    ms_col = f"{ms:.2f}"
                else:
                    ratio = ms / prev_ms if prev_ms > 0 else 0.0
                    ms_col = f"{ms:.2f} (x{ratio:.1f})"
                print(f"{n} | {ms_col} | {size_bytes}")
                prev_ms = ms

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lỗi: Chọn chức năng từ 1 đến 5.")


if __name__ == "__main__":
    main()