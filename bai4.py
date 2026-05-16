# Nhập vào một số nguyên dương
n = int(input("Nhap mot so nguyen duong: "))

# Lưu lại giá trị ban đầu của n để so sánh sau này
so_ban_dau = n
so_dao_nguoc = 0

# Vòng lặp tách số và đảo ngược
while n > 0:
    chu_so_cuoi = n % 10              # Lấy ra chữ số cuối cùng
    so_dao_nguoc = (so_dao_nguoc * 10) + chu_so_cuoi  # Đắp vào số đảo ngược
    n = n // 10                       # Cắt bỏ chữ số cuối cùng khỏi n

# Kiểm tra kết quả
if so_ban_dau == so_dao_nguoc:
    print(f"So {so_ban_dau} la so doi xung")
else:
    print(f"So {so_ban_dau} khong phai la so doi xung")