order_list = ["GE001", "GE002", "GE003"]

while True:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("hãy nhập vào lựa chọn: ")

    if not choice in ["1", "2", "3", "4", "5"]:
        print("lựa chọn không hợp lệ!")
        continue

    if choice == "1":
        if order_list == "":
            print("danh sách rỗng")
            continue

        else:
            print("Danh sách đơn hàng hiện tại:")
            for i in range(len(order_list)):
                print(f"{i + 1}. {order_list[i]}")

    elif choice == "2":
        new_order = input("hãy nhập vào mã đơn hàng mới: ").strip()

        new_order = new_order.upper()

        order_list.append(new_order)

    elif choice == "3":   
        order_code = input("hãy nhập vào mã cần tìm:").strip().upper()

        if order_code in order_list:
            order_list.remove(order_code)
            print("đã xóa thành công")

        else:
            print("không tìm thấy mã này!")

    elif choice == "4":
        print("đã thoát chương trình")
        break
    
    else:
        print("lựa chọn không hợp lệ! vui lòng nhập lại!")
        continue

#     Khởi tạo:

# order_list = ["GE001", "GE002", "GE003"]

# Lặp vô hạn:

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu lựa chọn = "1":
#         Nếu danh sách rỗng:
#             In "Danh sách đơn hàng hiện đang trống."
#         Ngược lại:
#             In toàn bộ đơn hàng

#     Nếu lựa chọn = "2":
#         Nhập mã đơn hàng mới
#         Chuẩn hóa bằng strip() và upper()
#         Thêm vào danh sách
#         Thông báo thêm thành công

#     Nếu lựa chọn = "3":
#         Nhập mã đơn hàng cần xóa
#         Chuẩn hóa bằng strip() và upper()

#         Nếu mã tồn tại:
#             Xóa khỏi danh sách
#             Thông báo xóa thành công
#         Ngược lại:
#             In "Không tìm thấy mã đơn hàng cần xóa!"

#     Nếu lựa chọn = "4":
#         In "Thoát chương trình."
#         Kết thúc vòng lặp

#     Ngược lại:
#         In "Lựa chọn không hợp lệ, vui lòng nhập lại!"







