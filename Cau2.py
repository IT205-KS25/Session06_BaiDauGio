fail_products = 0

while True:
    product_amount = int(input("Nhập vào số lượng hàng lỗi: "))
    fail_products += product_amount
    user_opinion = input("Bạn có muốn tiếp tục nhập số lượng hàng lỗi không? (1-Có / (-1)-Không): ")

    if int(user_opinion) == -1:
        print(f"Tổng số hàng lỗi thu hồi trong ngày là: {fail_products} đơn hàng")
        break