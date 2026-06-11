class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, name, price):
        self.products.append({"name": name, "price": price})

    def remove_product(self, name):
        for i, item in enumerate(self.products):
            if item["name"] == name:
                del self.products[i]
                break

    def is_empty(self):
        return len(self.products) == 0

    def calculate_total(self):
        return sum(item["price"] for item in self.products)

    def display_cart(self):
        if self.is_empty():
            print("Giỏ hàng rỗng.")
        else:
            for item in self.products:
                print(f"Tên: {item['name']}, Giá: {item['price']}")

    def clear_cart(self):
        self.products.clear()

if __name__ == '__main__':
    cart = ShoppingCart()
    while True:
        print("\nMenu: 2. Thêm | 3. Xóa | 4. Kiểm tra rỗng | 5. Tổng tiền | 6. Hiển thị | 7. Xóa toàn bộ")
        choice = input("Nhập lựa chọn (2-7): ")
        
        if choice == '2':
            name = input("Nhập tên SP: ")
            price = float(input("Nhập giá SP: "))
            cart.add_product(name, price)
        elif choice == '3':
            name = input("Nhập tên SP cần xóa: ")
            cart.remove_product(name)
        elif choice == '4':
            print("Giỏ hàng rỗng" if cart.is_empty() else "Giỏ hàng không rỗng")
        elif choice == '5':
            print(f"Tổng tiền: {cart.calculate_total()}")
        elif choice == '6':
            cart.display_cart()
        elif choice == '7':
            cart.clear_cart()
            print("Đã xóa toàn bộ giỏ hàng.")
            
        thoat = input("Có muốn thoát khỏi chương trình không? ")
        if thoat == "yes":
            break

