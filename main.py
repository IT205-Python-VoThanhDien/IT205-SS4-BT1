total_cost = int(input("Nhập tổng số tiền ban đầu của hóa đơn: "))
discount = 0

if total_cost >= 500000:
    discount = total_cost / 10
    
print(f"Số tiền thực tế khách phải trả: {total_cost - discount}")
print(f"Số tiền được giảm giá: {discount}")