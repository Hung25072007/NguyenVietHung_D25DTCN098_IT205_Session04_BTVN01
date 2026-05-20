total_bill = int(input("Nhập vào tổng tiền hoá đơn ban đầu: "))

if total_bill > 500000 :
    discount_amount = total_bill*0.1
else :
    discount_amount = 0

total_paid = total_bill - discount_amount

print("---HOÁ ĐƠN THANH TOÁN RIKKEI STORE---")
print("Số tiền được giảm giá: ",discount_amount, "VNĐ")
print("Số tiền khách phải trả là: ",total_paid, "VNĐ")