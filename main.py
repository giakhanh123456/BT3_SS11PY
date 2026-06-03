product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")

    choice = int(input("Nhập lựa chọn của bạn: "))

    if choice == 1:
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i, item in enumerate(product_list):
                print(f"{i + 1}. Mã SP: {item["product_id"]} | Tên: {item["product_name"]} | Giá: {item["price"]} | Số lượng: {item["quantity"]}")

    elif choice == 2:
        prod_id = input("Nhập mã sản phẩm: ").strip().upper()
        if any(prod_id == item["product_id"] for item in product_list):
            print("Mã sản phẩm bị trùng")
            continue
        prod_name = input("Nhập tên sản phẩm: ").strip()
        price = int(input("Nhập giá sản phẩm: "))
        quantity = int(input("Nhập số lượng sản phẩm: "))

        product_list.append({
            "product_id": prod_id,
            "product_name": prod_name,
            "price": price,
            "quantity": quantity
        })

    elif choice == 3:
        prod_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        if any(prod_id == item["product_id"] for item in product_list):
            new_name = input("Tên sản phẩm: ")
            new_price = int(input("Giá sản phẩm: "))
            new_stock = int(input("Số lượng tồn kho: "))
            if new_price <= 0 or new_stock <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue

            for item in product_list:
                if item["product_id"] == prod_id:
                    item["product_name"] = new_name
                    item["price"] = new_price
                    item["quantity"] = new_stock
                    print("Cập nhật sản phẩm thành công.")
                    break

        else:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == 4:
        del_prod = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        if any(del_prod == item["product_id"] for item in product_list):
            product_list = [item for item in product_list if item["product_id"] != del_prod]
            print("Xóa thành công.")
        
        else:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == 5:
        print("Thoát chương trình.")

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")