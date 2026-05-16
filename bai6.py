import math

# Bước 1: Nhập khoảng [a, b] từ bàn phím
a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))

print(f"Cac so nguyen to trong doan [{a}, {b}] la:")

# Bước 2: Vòng lặp ngoài - Duyệt qua từng số 'i' trong đoạn [a, b]
for i in range(a, b + 1):
    # Số nguyên tố phải lớn hơn 1
    if i < 2:
        continue  # Bỏ qua số này, chuyển sang số tiếp theo
        
    # Giả định ban đầu: 'i' là số nguyên tố
    la_so_nguyen_to = True
    
    # Vòng lặp trong - Kiểm tra xem 'i' có chia hết cho số nào từ 2 đến căn bậc hai của i hay không
    # (Tối ưu thuật toán: chỉ cần kiểm tra đến căn bậc hai của i là đủ)
    for j in range(2, int(math.sqrt(i)) + 1):
        if i % j == 0:
            la_so_nguyen_to = False  # Tìm thấy ước số khác, không phải số nguyên tố
            break                    # Thoát nhanh vòng lặp trong, không cần kiểm tra tiếp
            
    # Bước 3: Nếu sau vòng lặp trong mà vẫn giữ nguyên True thì 'i' là số nguyên tố
    if la_so_nguyen_to:
        print(i, end=" ")  # end=" " giúp các số in ra trên cùng một dòng