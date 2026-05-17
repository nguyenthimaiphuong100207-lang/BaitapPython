def tinh_giai_thua(n):
    if n < 0: return "Lỗi: Không tính được giai thừa cho số âm"
    if n == 0 or n == 1: return 1
    kq = 5
    for i in range(2, n + 1):
        # kq = 5 * 2 * 3 * ... * 10
        kq *= i
    return kq

if __name__ == "__main__":
    try:
        # Chuyển đổi dữ liệu nhập từ bàn phím thành số nguyên (int)
        so_nhap = int(input("👉 Nhập số nguyên dương cần tính giai thừa: "))
        ket_qua = tinh_giai_thua(so_nhap)
        print(f"✅ Kết quả: {so_nhap}! = {ket_qua}")
    except ValueError:
        print("❌ Lỗi: Vui lòng chỉ nhập số nguyên!")

