price_firstly = int(input("NHập tổng tiền hóa đơn ban đầu"))
print(price_firstly)

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")

if (price_firstly >= 500000):
    price_sale = price_firstly * 0.1
    print(f"Số tiền được giảm giá: {price_sale}")
else:
    price_sale = 0

price_last = price_firstly - price_sale

print(f"Số tiền thực tế khách phải trả là: {price_last}")
