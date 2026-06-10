from functools import reduce

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_labels():
    print("--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {id:<10} | Tên: {name:<20} | Giá: {price} VND | Rating: {rating}*"

    for product in product_list:
        parts = product.split("-")

        if len(parts) != 4:
            print(f"Bỏ qua sản phẩm {parts[0]} do sai cấu trúc dữ liệu")
            continue

        data = {
            "id": parts[0],
            "name": parts[1],
            "price": f"{int(parts[2]):,}",
            "rating": parts[3]
        }

        print(template.format_map(data))


def sort_products():
    print("--- SẮP XẾP SẢN PHẨM ---")

    def sort_key(product):
        parts = product.split("-")

        if len(parts) != 4:
            return (999, 999999999)

        try:
            price = int(parts[2])
            rating = float(parts[3])
            return (-rating, price)
        except ValueError:
            return (999, 999999999)

    product_list.sort(key=sort_key)

    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for i, product in enumerate(product_list, start=1):
        print(f"{i}. {product}")


def calculate_total_value():
    print("--- TỔNG GIÁ TRỊ KHO ---")

    prices = []

    for product in product_list:
        parts = product.split("-")

        if len(parts) != 4:
            print(f"Bỏ qua sản phẩm {parts[0]} do sai cấu trúc dữ liệu")
            continue

        if not parts[2].isdigit():
            print(f"Bỏ qua sản phẩm {parts[0]} do giá không hợp lệ")
            continue

        prices.append(int(parts[2]))

    total = reduce(lambda x, y: x + y, prices, 0)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")

    return total


menu = """
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm
2. Sắp xếp sản phẩm thông minh
3. Tính tổng giá trị kho hàng
4. Đóng hệ thống
================================================
"""

while True:
    print(menu)

    choice = input("Chọn chức năng (1-4): ").strip()

    if choice == "1":
        display_labels()

    elif choice == "2":
        sort_products()

    elif choice == "3":
        calculate_total_value()

    elif choice == "4":
        print("Đóng hệ thống thành công!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 4!")