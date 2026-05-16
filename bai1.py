# Bước 1: Yêu cầu người dùng nhập một số nguyên từ bàn phím
# Hàm input() nhận dữ liệu dạng chuỗi, cần dùng int() để ép kiểu sang số nguyên
so_nguyen = int(input("Nhap mot so nguyen: "))

# Bước 2 & 3: Kiểm tra điều kiện và in kết quả ra màn hình
if so_nguyen > 0:
    print("So vua nhap la so duong")
elif so_nguyen < 0:
    print("So vua nhap la so am")
else:
    print("So vua nhap la so khong (0 khong phai am cung khong phai duong)")