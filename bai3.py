# Bước 1: Nhập dữ liệu và chuyển thành kiểu số nguyên
so_nguyen = int(input("Nhap mot so nguyen: "))

# Bước 2 & 3: Kiểm tra các điều kiện theo thứ tự ưu tiên và in kết quả

if so_nguyen % 3 == 0 and so_nguyen % 5 == 0:
    print("So vua nhap chia het cho ca 3 va 5")
elif so_nguyen % 3 == 0:
    print("So vua nhap chia het cho 3")
elif so_nguyen % 5 == 0:
    print("So vua nhap chia het cho 5")
else:
    print("So vua nhap khong chia het cho 3 cung khong chia het cho 5")