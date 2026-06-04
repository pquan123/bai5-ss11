product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-6): ")
    
    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            stt = 1
            for prod in product_list:
                trang_thai = ""
                if prod["quantity"] == 0:
                    trang_thai = "Hết hàng"
                elif prod["quantity"] <= 5:
                    trang_thai = "Sắp hết hàng"
                else:
                    trang_thai = "Còn hàng"
                
                print(f"{stt}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | Giá: {prod['price']} | Tồn kho: {prod['quantity']} | Đã bán: {prod['sold']} | Đổi trả: {prod['returned']} | Giảm giá: {prod['discount']}% | Trạng thái: {trang_thai}")
                stt += 1
                
    elif choice == "2":
        raw_id = input("Nhập mã sản phẩm khách muốn mua: ")
        prod_id = raw_id.strip().upper()
        
        found_product = None
        for prod in product_list:
            if prod["product_id"] == prod_id:
                found_product = prod
                break
                
        if found_product is None:
            print("Không tìm thấy sản phẩm cần bán")
        else:
            qty_str = input("Nhập số lượng khách mua: ")
            if qty_str.isdigit():
                buy_qty = int(qty_str)
                if buy_qty > 0:
                    if buy_qty <= found_product["quantity"]:
                        found_product["quantity"] -= buy_qty
                        found_product["sold"] += buy_qty
                        
                        gia_sau_giam = found_product["price"] * (100 - found_product["discount"]) / 100
                        tong_tien = gia_sau_giam * buy_qty
                        
                        print(f"Bán hàng thành công! Tổng tiền khách cần thanh toán: {int(tong_tien)}")
                    else:
                        print("Số lượng trong kho không đủ để bán")
                else:
                    print("Số lượng mua/Nhập kho không hợp lệ")
            else:
                print("Số lượng mua/Nhập kho không hợp lệ")
                
    elif choice == "3":
        raw_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ")
        prod_id = raw_id.strip().upper()
        
        found_product = None
        for prod in product_list:
            if prod["product_id"] == prod_id:
                found_product = prod
                break
                
        if found_product is None:
            print("Không tìm thấy sản phẩm cần đổi trả")
        else:
            qty_str = input("Nhập số lượng đổi/trả: ")
            if qty_str.isdigit():
                return_qty = int(qty_str)
                if return_qty > 0:
                    if return_qty <= found_product["sold"]:
                        found_product["sold"] -= return_qty
                        found_product["quantity"] += return_qty
                        found_product["returned"] += return_qty
                        
                        gia_sau_giam = found_product["price"] * (100 - found_product["discount"]) / 100
                        tien_hoan = gia_sau_giam * return_qty
                        
                        print(f"Xử lý đổi trả thành công! Số tiền hoàn lại cho khách: {int(tien_hoan)}")
                    else:
                        print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                else:
                    print("Số lượng mua/Nhập kho không hợp lệ")
            else:
                print("Số lượng mua/Nhập kho không hợp lệ")
                
    elif choice == "4":
        raw_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ")
        prod_id = raw_id.strip().upper()
        
        found_product = None
        for prod in product_list:
            if prod["product_id"] == prod_id:
                found_product = prod
                break
                
        if found_product is None:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
        else:
            discount_str = input("Nhập phần trăm giảm giá: ")
            if discount_str.isdigit():
                discount_val = int(discount_str)
                if 0 <= discount_val <= 70:
                    found_product["discount"] = discount_val
                    print("Áp dụng giảm giá thành công!")
                else:
                    print("Phần trăm giảm giá không hợp lệ")
            else:
                print("Phần trăm giảm giá không hợp lệ")
                
    elif choice == "5":
        raw_id = input("Nhập mã sản phẩm cần nhập thêm: ")
        prod_id = raw_id.strip().upper()
        
        found_product = None
        for prod in product_list:
            if prod["product_id"] == prod_id:
                found_product = prod
                break
                
        if found_product is None:
            print("Không tìm thấy sản phẩm cần bán/Nhập kho")
        else:
            qty_str = input("Nhập số lượng nhập thêm: ")
            if qty_str.isdigit():
                add_qty = int(qty_str)
                if add_qty > 0:
                    found_product["quantity"] += add_qty
                    print("Nhập thêm hàng vào kho thành công!")
                else:
                    print("Số lượng mua/Nhập kho không hợp lệ")
            else:
                print("Số lượng mua/Nhập kho không hợp lệ")
                
    elif choice == "6":
        print("Thoát chương trình.")
        break
        
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')