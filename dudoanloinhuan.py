def cong_thuc_lai_kep(tien_goc, lai_suat_nam):
    """Tính lãi kép hàng tháng."""
    lai_suat_thang = (lai_suat_nam / 100) / 12
    tong_tien = tien_goc * (1 + lai_suat_thang) ** 12
    loi_nhuan = tong_tien - tien_goc
    return loi_nhuan, tong_tien

def main():
    print("--- 🏦 CHƯƠNG TRÌNH DỰ BÁO TÀI CHÍNH ---")
    try:
        # Nhập các thông số đầu vào
        goc = float(input("1. Nhập số tiền vốn ban đầu (VNĐ): "))
        lai = float(input("2. Nhập lãi suất năm (%): "))
      
        # Gọi hàm tính toán
        lai_thuan, tong = cong_thuc_lai_kep(goc, lai)

        print("-" * 30)
        print(f"📊 Kết quả dự báo sau 12 tháng:")
        print(f"   - Tiền lãi nhận được: {lai_thuan:,.0f} VNĐ")
        print(f"   - Tổng số tiền cuối kỳ: {tong:,.0f} VNĐ")
        
    except ValueError:
        print("❌ Lỗi: Vui lòng nhập đúng định dạng số!")

if __name__ == "__main__":
    main()