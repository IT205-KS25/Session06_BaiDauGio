ton_kho = 100

while True:
    product_amount = int(input("Nhập vào số lượng muốn xuất: "))
    if product_amount < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
        continue
    
    if product_amount > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
        continue
    else:
        ton_kho= ton_kho-product_amount
        print("=> Xuất kho thành công!")
        print(f"Tồn kho còn lại: {ton_kho} đơn hàng")
        break