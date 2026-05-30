inventory = [
    {"id": "SP001", "name": "Áo polo nam", "price": 299000, "stock": 20, "sold": 5},
    {"id": "SP002", "name": "Quần kaki nam", "price": 399000, "stock": 8, "sold": 3},
    {"id": "SP003", "name": "Váy công sở nữ", "price": 459000, "stock": 3, "sold": 7}
]

while True:
    choice = input('''
    ===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
    1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
    2. Bán sản phẩm cho khách hàng
    3. Nhập thêm hàng vào kho
    4. Xem báo cáo doanh thu
    5. Thoát chương trình
    Vui lòng chọn chức năng (1-5): ''').strip()
    match choice:
        case "1":
            if not inventory:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, item in enumerate(inventory, start=1):
                    if item["stock"] == 0:
                        status = "Hết hàng"
                    elif item["stock"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                        
                    print(f"{index}. Mã SP: {item['id']} | Tên: {item['name']} | Giá: {item['price']} | Tồn kho: {item['stock']} | Đã bán: {item['sold']} | Trạng thái: {status}")

        case "2":
            query = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            target = None
            for item in inventory:
                if item["id"] == query:
                    target = item
                    break
            
            if target is None:
                print("Không tìm thấy sản phẩm cần bán!")
                continue
                
            entry = input("Nhập số lượng khách mua: ").strip()
            if not entry.isdigit():
                print("Số lượng mua không hợp lệ!")
                continue
                
            quantity = int(entry)
            if quantity <= 0 or quantity > target["stock"]:
                print("Số lượng mua không hợp lệ hoặc không đủ hàng!")
                continue
                
            target["stock"] -= quantity
            target["sold"] += quantity
            total = quantity * target["price"]
            print(f"Bán hàng thành công! Tổng tiền khách cần thanh toán: {total} VND")
        case "3":
            query = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            target = None
            for item in inventory:
                if item["id"] == query:
                    target = item
                    break
            
            if target is None:
                print("Không tìm thấy sản phẩm cần nhập kho!")
                continue
                
            entry = input("Nhập số lượng nhập thêm: ").strip()
            if not entry.isdigit():
                print("Số lượng nhập kho không hợp lệ!")
                continue
                
            quantity = int(entry)
            if quantity <= 0:
                print("Số lượng nhập kho không hợp lệ!")
                continue
                
            target["stock"] += quantity
            print(f"Nhập kho thành công! Tồn kho hiện tại của {target['name']}: {target['stock']}")
        case "4":
            revenue = 0
            highest = 0
            popular = ""
            active = False
            summary = ""
            for index, item in enumerate(inventory, start=1):
                sales = item["price"] * item["sold"]
                revenue += sales
                summary += f"{index}. {item['name']} | Đã bán: {item['sold']} | Doanh thu: {sales}\n" 
                if item["sold"] > highest:
                    highest = item["sold"]
                    popular = item["name"] 
                if item["sold"] > 0:
                    active = True
            if not active:
                print("Chưa có doanh thu phát sinh.")
            else:
                print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
                print(summary.strip())
                print("-------------------------------------------")
                print(f"Tổng doanh thu: {revenue}")
                print(f"Sản phẩm bán chạy nhất: {popular}")
        case "5":
            print("Thoát chương trình.")
            break
        case _:
            print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')