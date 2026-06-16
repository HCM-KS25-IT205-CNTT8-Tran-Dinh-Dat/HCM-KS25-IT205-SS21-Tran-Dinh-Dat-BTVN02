import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []


class ItemNotFoundError(Exception):
    pass


class InvalidQuantityError(Exception):
    pass


def show_menu():
    """Hiển thị thực đơn"""

    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in DRINK_MENU.items():
        print(
            f"[{code}] - {item['name']} - "
            f"{item['price']:,} VNĐ"
        )


def add_to_order():
    """Thêm món vào giỏ"""

    try:
        print("\n--- THÊM MÓN VÀO GIỎ ---")

        drink_code = input(
            "Nhập mã đồ uống: "
        ).strip().upper()

        if drink_code not in DRINK_MENU:
            raise ItemNotFoundError

        quantity = int(
            input("Nhập số lượng: ")
        )

        if quantity <= 0:
            raise InvalidQuantityError

        current_order.append(
            {
                "code": drink_code,
                "quantity": quantity
            }
        )

        logging.info(
            f"Added {quantity} of "
            f"{drink_code} to order"
        )

        print(
            f"Đã thêm {quantity} x "
            f"{DRINK_MENU[drink_code]['name']} "
            f"vào giỏ hàng."
        )

    except ValueError:

        print(
            "Vui lòng nhập số lượng "
            "là một số nguyên!"
        )

        logging.error(
            "ValueError - Invalid quantity input"
        )

    except ItemNotFoundError:

        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

        logging.warning(
            f"ItemNotFoundError - Code: "
            f"{drink_code}"
        )

    except InvalidQuantityError:

        print("Số lượng phải lớn hơn 0!")

        logging.warning(
            f"InvalidQuantityError - "
            f"Quantity: {quantity}"
        )


def calculate_total():
    """Tính tổng tiền"""

    total = 0

    for item in current_order:

        price = DRINK_MENU[
            item["code"]
        ]["price"]

        total += (
            price * item["quantity"]
        )

    return total


def view_order():
    """Xem giỏ hàng"""

    if not current_order:

        print(
            "\nGiỏ hàng trống, "
            "vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")

    print(
        "Mã SP | Tên đồ uống | "
        "Đơn giá | Số lượng | Thành tiền"
    )

    total = 0

    for item in current_order:

        code = item["code"]

        name = DRINK_MENU[
            code
        ]["name"]

        price = DRINK_MENU[
            code
        ]["price"]

        quantity = item["quantity"]

        subtotal = (
            price * quantity
        )

        total += subtotal

        print(
            f"{code} | {name} | "
            f"{price:,} | "
            f"{quantity} | "
            f"{subtotal:,} VNĐ"
        )

    print("-" * 50)

    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )


def checkout():
    """Thanh toán"""

    if not current_order:

        print(
            "Giỏ hàng trống, "
            "vui lòng chọn món "
            "(Chức năng 2)."
        )
        return

    total = calculate_total()

    print("\n--- THANH TOÁN ---")

    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )

    confirm = input(
        f"Xác nhận thanh toán "
        f"{total:,} VNĐ? (y/n): "
    ).lower()

    if confirm == "y":

        current_order.clear()

        logging.info(
            "Checkout successful"
        )

        print(
            "Thanh toán thành công."
        )

        print(
            "Giỏ hàng đã được làm trống."
        )

    elif confirm == "n":

        print(
            "Đã hủy thao tác thanh toán."
        )

    else:

        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )


while True:

    print("\n========== HIGHLANDS MINI POS ==========")
    print("1. Xem thực đơn")
    print("2. Thêm món vào giỏ")
    print("3. Xem giỏ hàng & Tính tổng tiền")
    print("4. Thanh toán & Xóa giỏ hàng")
    print("5. Thoát ca làm việc")
    print("========================================")

    choice = input(
        "Chọn chức năng (1-5): "
    )

    match choice:

        case "1":
            show_menu()

        case "2":
            add_to_order()

        case "3":
            view_order()

        case "4":
            checkout()

        case "5":

            logging.info(
                "Cashier logged out. "
                "System shutdown."
            )

            print(
                "Đã thoát ca làm việc. "
                "Hẹn gặp lại!"
            )

            break

        case _:
            print(
                "Lựa chọn không hợp lệ."
            )