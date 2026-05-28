order_list = ["GE001", "GE002", "GE003"]

while True:
    choice = input("""
            ===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
            1. Hiển thị danh sách đơn hàng
            2. Thêm đơn hàng mới
            3. Xóa đơn hàng theo mã
            4. Thoát chương trình
                   
            Mời bạn nhập chức năng: 
            """)
    if choice.isdigit():
        choice = int(choice)
        match choice:
            case 1:
                if len(order_list) == 0:
                    print("Danh sách đơn hàng đang trống")
                else:
                    print("Danh sách đơn hàng hiện tại: ")
                    for index, name in enumerate(order_list, start=1):
                        print(f"{index}. {name}")
            case 2:
                new_id_order = input("Hãy nhập mã đơn hàng mới: ")
                new_id_order_check = new_id_order.strip().upper()
                order_list.append(new_id_order_check)
                print(f"Danh sách đơn hàng: {order_list}")

            case 3:
                delete_order = input("Hãy nhập đơn hàng muốn xóa: ")
                if delete_order in order_list:
                    order_list.remove(delete_order)
                    print(f"Dánh sách đơn hàng: {order_list}")
                else:
                    print("Không tìm thấy mã đơn cần xóa")
            case 4:
                print("Thoát chương trình")
                exit()
            case _:
                print("Bạn hãy nhập số từ (1-4)")
    else:
        print("Hãy nhấp số nguyên")