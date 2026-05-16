# Bước 1: Nhập dữ liệu và chuyển đổi sang kiểu số nguyên
num = int(input("Nhap mot so nguyen: "))

# Bước 2: Kiểm tra tính chẵn lẻ bằng toán tử chia lấy dư (%)
if num % 2 == 0:
    print("So vua nhap la so chan")
else:
    print("So vua nhap la so le")