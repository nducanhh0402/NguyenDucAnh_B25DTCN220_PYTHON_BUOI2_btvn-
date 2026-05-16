# Bước 1: Nhập số nguyên dương n từ bàn phím
n = int(input("Nhap mot so nguyen duong n: "))

# Bước 2: Khởi tạo biến lưu kết quả giai thừa bằng 1
# (Không khởi tạo bằng 0 vì số nào nhân với 0 cũng bằng 0)
giai_thua = 1

# Bước 3: Dùng vòng lặp for để nhân dồn từ 1 đến n
# range(1, n + 1) sẽ chạy các số từ 1 đến n
for i in range(1, n + 1):
    giai_thua = giai_thua * i  # Hoặc viết ngắn gọn là: giai_thua *= i

# Bước 4: In kết quả ra màn hình
print(f"Giai thua cua {n} ({n}!) la: {giai_thua}")