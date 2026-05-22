# Câu 1 :
bill_price = int(input("Nhập đơn giá của sản phẩm : "))
quantity_product = int(input("Nhập số lượng mua : "))

total_money = bill_price*quantity_product

if total_money >= 1000000 :
    total_money = total_money*0.9
else : 
    total_money = total_money
    
print(f"Số tiền bạn phải thanh toán là : {total_money} ")

# Câu 2 :
password = 0
count_fail = 0
while (password != 123456) :
    input_password = int(input("Bạn hãy nhập mật khẩu : "))
    if input_password == 123456 :
        print("Đăng nhập thành công !")
        break
    else :
        print("Mật khẩu sai, vui lòng nhập lại !")
        count_fail += 1
    if count_fail > 3 :
        print("Tài khoản đã bị khóa !")
        break 
    
# Câu 3 :
total_quantity = 0
box_right = 0
box_quantity = 0
while box_quantity <= 0 :
    box_quantity = int(input("Nhập số lượng của từng thùng : "))
    if box_quantity < 0 :
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue 
    elif box_quantity == 0 :
        print("Đã kiểm đếm xong, đang kết thúc chương trình!")
        break
    else : 
        total_quantity += box_quantity
        box_right += 1
            
print(f"Tổng số thùng hàng hợp lệ đã đếm : {box_right}")
print(f"Tổng số lượng sản phẩm thu được : {total_quantity}")