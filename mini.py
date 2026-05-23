qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("     HE THONG QUAN LY KHO HANG")
    print("=" * 40)
    print("  1. Xem bao cao ton kho")
    print("  2. Nhap kho")
    print("  3. Xuat kho")
    print("  4. Canh bao hang ton kho thap")
    print("  5. Thoat chuong trinh")
    choice = input("Chon chuc nang (1-5): ").strip()

    if choice == "1":
        print(" Chuc nang: Xem bao cao ton kho")
        print(f'So luong laptop: {qty_laptop}')
        print(f'So luong dien thoai: {qty_phone}')
        print(f'So luong tablet: {qty_tablet}')
        
        stars = ""
        for i in range(qty_laptop):
             stars += "*"
             print(f"Laptop ({qty_laptop}): {stars}")

        stars = ""
        for i in range(qty_phone):
             stars += "*"
             print(f"Dien thoai ({qty_phone}): {stars}")

        stars = ""
        for i in range(qty_tablet):
             stars += "*"
             print(f"Tablet ({qty_tablet}): {stars}")
    
    elif choice == "2":
        print(" Chuc nang: Nhap kho")
        kind = int(input('Người dùng muốn nhập mặt hàng nào 1-laptop, 2-phone, 3-tablet: '))
        amount = int(input('Người dùng muốn nhập số lượng bao nhiêu: '))
        while amount < 0:
            print('Số lượng không hợp lệ, vui lòng nhập lại!')
            amount = int(input('Nhập số lượng: '))
        if kind == 1:
            qty_laptop += amount
        elif kind == 2:
            qty_phone += amount
        elif kind == 3:
            qty_tablet += amount
        else:
            print('Lựa chọn không hợp lệ')
    elif choice == "3":
        print(" Chuc nang: Xuat kho")
        kind = int(input('Người dùng muốn xuất mặt hàng nào 1-laptop, 2-phone, 3-tablet: '))
        amount = int(input('Người dùng muốn xuất số lượng bao nhiêu: '))
        while amount < 0:
            print('Số lượng không hợp lệ, vui lòng nhập lại!')
            amount = int(input('Nhập số lượng: '))
        if kind == 1:
            if amount > qty_laptop:
                print('Không đủ hàng')
                break
            else:
                qty_laptop -= amount
        elif kind == 2:
            if amount > qty_phone:
                print('Không đủ hàng')
                break
            else:
                qty_phone -= amount
        elif kind == 3:
            if amount > qty_tablet:
                print('Không đủ hàng')
                break
            else:
                qty_tablet -= amount
        else:
            print('Lựa chọn không hợp lệ')
    elif choice == "4":
        print(" Chuc nang: Canh bao hang ton kho thap")
        if qty_laptop < 10:
            print(f'[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm)')
        if qty_phone < 10:
            print(f'[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {qty_phone} sản phẩm)')
        if qty_tablet < 10:
            print(f'[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {qty_tablet} sản phẩm)')
    elif choice == "5":
        print("Tam biet!")
        break
    else:
        print("Lua chon khong hop le. Vui long nhap 1-5.")