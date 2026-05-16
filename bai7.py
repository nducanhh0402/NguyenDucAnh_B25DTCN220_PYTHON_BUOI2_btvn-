# Bước 1: Nhập vào 3 số nguyên đại diện cho 3 cạnh
a = int(input("a = "))
b = int(input("b = "))
c = int(input("c = "))

# Bước 2: Kiểm tra điều kiện bất đẳng thức tam giác
# Cả 3 điều kiện tổng hai cạnh lớn hơn cạnh còn lại phải đồng thời thỏa mãn
if (a + b > c) and (a + c > b) and (b + c > a):
    print("La 3 canh tam giac")
else:
    print("Khong phai 3 canh tam giac")