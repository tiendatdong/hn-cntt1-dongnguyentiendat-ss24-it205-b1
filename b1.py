#Thuộc tính total_amount là public  
#Bất kỳ ai cũng có thể gán lại giá trị trực tiếp (order_table1.total_amount = 0), dẫn đến gian lận.

#Phương thức update_vat_rate thay đổi Class Attribute qua Instance  
#Khi gọi order_table1.update_vat_rate(0.08), chỉ đối tượng order_table1 thay đổi, còn order_table2 vẫn giữ VAT cũ. Điều này gây không nhất quán trong hệ thống.
class CoffeeOrder:
    __vat_rate = 0.10  # private class attribute

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  # private instance attribute

    # Getter cho total_amount
    def get_total_amount(self):
        return self.__total_amount

    # Thêm món ăn vào hóa đơn
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Tính tổng tiền (có VAT)
    def calculate_final_bill(self):
        return self.__total_amount + (self.__total_amount * CoffeeOrder.__vat_rate)

    # Class method để cập nhật VAT cho toàn hệ thống
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 < new_rate < 1:  # kiểm tra hợp lệ
            cls.__vat_rate = new_rate

# --- Sử dụng ---
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

CoffeeOrder.update_vat_rate(0.08)  # cập nhật VAT cho toàn hệ thống

print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
print(f"Tổng tiền Bàn 2 (sau VAT): {order_table2.calculate_final_bill()} VNĐ")
