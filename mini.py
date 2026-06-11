def show_orders(order_list):
    if len(order_list) == 0:
        print("\n[ERROR] Danh sách đơn hàng trống!")
        return

    print("\n" + "=" * 70)
    print(f"{'Mã ĐH':<10} {'Tên Đại Lý':<25} {'Giá Trị(VND)':>15} {'Trạng Thái':>15}")
    print("=" * 70)

    for order in order_list:
        print(
            f"{order['id']:<10} "
            f"{order['name']:<25} "
            f"{order['price']:>15,} "
            f"{order['status']:>15}"
        )

    print("=" * 70)


def add_order(order_list):
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip()

        if order_id == "":
            print("[ERROR] Mã đơn hàng không được để trống!")
            continue

        break

    for order in order_list:
        if order["id"].lower() == order_id.lower():
            print("ERR-01: Mã đơn hàng đã tồn tại!")
            return

    while True:
        agency_name = input("Nhập tên đại lý: ").strip()

        if agency_name == "":
            print("[ERROR] Tên đại lý không được để trống!")
            continue

        break

    while True:
        try:
            order_price = int(input("Nhập giá trị đơn hàng: "))

            if order_price <= 0:
                print("[ERROR] Giá trị đơn hàng phải lớn hơn 0!")
                continue

            break

        except ValueError:
            print("[ERROR] Vui lòng nhập số nguyên hợp lệ!")

    new_order = {
        "id": order_id,
        "name": agency_name,
        "price": order_price,
        "status": "Unpaid"
    }

    order_list.append(new_order)

    print("Tạo đơn hàng thành công!")


def update_order_status(order_list):
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    if order_id == "":
        print("[ERROR] Mã đơn hàng không được để trống!")
        return

    for order in order_list:
        if order["id"].lower() == order_id.lower():

            if order["status"] == "Paid":
                print("ERR-04: Đơn hàng đã được thanh toán trước đó!")
                return

            order["status"] = "Paid"
            print("Cập nhật trạng thái thanh toán thành công!")
            return

    print("ERR-03: Không tìm thấy mã đơn hàng!")


def calculate_revenue(order_list):
    total_revenue = 0

    for order in order_list:
        if order["status"] == "Paid":
            total_revenue += order["price"]

    discount_percent = 0

    if total_revenue >= 100_000_000:
        discount_percent = 5

    discount_amount = total_revenue * discount_percent / 100

    return total_revenue, discount_percent, discount_amount


def show_revenue(order_list):
    total_revenue, discount_percent, discount_amount = calculate_revenue(order_list)

    print("\n===== THỐNG KÊ DOANH THU =====")
    print(f"Tổng doanh thu thực tế : {total_revenue:,.0f} VND")
    print(f"Tỷ lệ chiết khấu       : {discount_percent}%")
    print(f"Tiền chiết khấu        : {discount_amount:,.0f} VND")


def show_menu():
    print("\n========== QUẢN LÝ ĐƠN HÀNG ==========")
    print("1. Xem danh sách đơn hàng")
    print("2. Tạo mới đơn hàng đại lý")
    print("3. Cập nhật trạng thái thanh toán")
    print("4. Tính tổng doanh thu & Chiết khấu")
    print("5. Thoát chương trình")
    print("======================================")


def main():
    orders = [
        {
            "id": "HD01",
            "name": "Dai ly Hoang Long",
            "price": 45000000,
            "status": "Paid"
        },
        {
            "id": "HD02",
            "name": "Tap hoa Minh Thu",
            "price": 15000000,
            "status": "Unpaid"
        }
    ]

    while True:
        show_menu()

        try:
            choice = int(input("Nhập lựa chọn: "))
        except ValueError:
            print("[ERROR] Vui lòng nhập số từ 1 đến 5!")
            continue

        match choice:
            case 1:
                show_orders(orders)

            case 2:
                add_order(orders)

            case 3:
                update_order_status(orders)

            case 4:
                show_revenue(orders)

            case 5:
                print("Cảm ơn bạn đã sử dụng chương trình!")
                break

            case _:
                print("[ERROR] Lựa chọn không hợp lệ!")


main()