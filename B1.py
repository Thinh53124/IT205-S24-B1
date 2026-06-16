"""
Phân tích lỗi:

1. Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài vi phạm tính:
Đóng gói (Encapsulation), vì dữ liệu nội bộ của đối tượng có thể bị truy cập và chỉnh sửa tự do.

2. Để kích hoạt cơ chế Name Mangling trong Python, thuộc tính total_amount nên được đổi thành: 
__total_amount.

3. Để cho phép các phần khác của chương trình đọc giá trị tổng tiền nhưng không được phép sửa đổi trực tiếp:
cần sử dụng Decorator @property.

4. Tại dòng lệnh self.vat_rate = new_rate, Python tạo một biến instance vat_rate mới cho đối tượng hiện tại, che khuất (shadow) biến lớp CoffeeOrder.vat_rate thay vì cập nhật biến lớp.

5. Để thay đổi vat_rate cho toàn bộ các đối tượng trong hệ thống, phương thức update_vat_rate cần được chuyển thành:
Class Method bằng Decorator @classmethod và thay tham số self bằng cls.


"""

# Hệ thống quản lý hóa đơn Rikkei Coffee

class CoffeeOrder:
    # Class Attribute
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate

# --- KỊCH BẢN TẤN CÔNG & LỖI HỆ THỐNG ---
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

# Cấm sửa đổi
try:
    CoffeeOrder.total_amount = 0
except AttributeError:
    print("Không thể sửa trực tiếp tổng tiền hóa đơn!")

# Cập nhật VAT toàn hệ thống xuống 8%
CoffeeOrder.update_vat_rate(0.08)

print("\n--- THÔNG TIN HÓA ĐƠN ---")
print(f"Tổng tiền Bàn 1: {order_table1.total_amount} VNĐ")
print(f"Tổng tiền sau VAT Bàn 1: {order_table1.calculate_final_bill()} VNĐ")

print(f"Tổng tiền Bàn 2: {order_table2.total_amount} VNĐ")
print(f"Tổng tiền sau VAT Bàn 2: {order_table2.calculate_final_bill()} VNĐ")

print(f"VAT Bàn 1: {order_table1.vat_rate * 100}%")
print(f"VAT Bàn 2: {order_table2.vat_rate * 100}%")