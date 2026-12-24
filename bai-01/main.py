from bang_gia import (
    add_item,
    cheapest_k,
    make_items,
    sort_selection,
    update_price,
)


def print_menu():
    print("===== BÁCH HÓA XANH - BẢNG GIÁ RAU CỦ =====")
    print("1. Xem bảng giá (thấp đến cao)")
    print("2. Thêm mặt hàng")
    print("3. Đổi giá")
    print("4. Xem k món rẻ nhất")
    print("5. Thoát")


def print_items(items):
    for i, (name, price) in enumerate(items, start=1):
        print(f"{i}. {name} - {price} đ/kg")


def main():
    items = make_items()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print_items(sort_selection(items))
        elif choice == "2":
            name = input("Tên mặt hàng: ")
            price = input("Giá (đồng/kg): ")
            ok, msg = add_item(items, name, price)
            print(msg if ok else f"Lỗi: {msg}")
        elif choice == "3":
            name = input("Tên mặt hàng: ")
            price = input("Giá mới (đồng/kg): ")
            ok, msg = update_price(items, name, price)
            print(msg if ok else f"Lỗi: {msg}")
        elif choice == "4":
            k = input("Nhập k: ")
            ok, result = cheapest_k(items, k)
            if ok:
                print_items(result)
            else:
                print(f"Lỗi: {result}")
        elif choice == "5":
            print(f"Số mặt hàng: {len(items)}")
            break
        else:
            print("Lỗi: Vui lòng chọn từ 1 đến 5")

        print()
        print("[menu chính]")


if __name__ == "__main__":
    main()