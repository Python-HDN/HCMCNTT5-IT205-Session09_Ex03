def menu ():
    print ("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print ("1. Hiển thị danh sách đơn hàng")
    print ("2. Thêm đơn hàng mới")
    print ("3. Xóa đơn hàng theo mã")
    print ("4. Thoát chương trình")
    
def main ():
    order_list = ["GE001", "GE002", "GE003"]
    while True:
        menu()
        choice = input("Nhập vào lựa chọn của bạn: ")
        match choice:
            case "1":
                if len(order_list) == 0:
                    print ("Danh sách đơn hàng hiện đang trống.")
                else:
                    print("Danh sách đơn hàng hiện tại")
                    for i in range (len(order_list)):
                        print (f"{i+1}. {order_list[i]}")
            case "2":
                input_order = input ("Nhập mã đơn hàng mới: ")
                input_order = input_order.strip().upper()
                order_list.append(input_order)
                print (f"Thêm thành công {input_order}")
            case "3":
                delete_order = input ("Nhập mã đơn hàng cần xóa: ")
                delete_order = delete_order.upper().strip()
                if delete_order not in order_list:
                    print ("Không tìm thấy mã đơn hàng cần xóa!")
                else:
                    for i in range (len(order_list)-1, -1, -1):
                        if (delete_order == order_list[i]):
                            order_list.pop(i)
                    print ("Xóa thành công.")
            case "4":
                print ("Thoát chương trình thành công")
                break
            case _:
                print ("Lựa chọn không hợp lệ, vui lòng nhập lại!")

if __name__ == "__main__":
    main()