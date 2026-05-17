def tinh_trung_binh(day_so):
    if not day_so: return 0
    return sum(day_so) / len(day_so)

if __name__ == "__main__":
    try:
        # Nhập một chuỗi, ví dụ: "10 20 30"
        chuoi_nhap = input("👉 Nhập dãy số của bạn (cách nhau bởi dấu cách): ")
        
        # Tách chuỗi thành danh sách các số thực (float)
        danh_sach_so = [float(x) for x in chuoi_nhap.split(" ")]
        
        if danh_sach_so:
            kq = tinh_trung_binh(danh_sach_so)
            print(f"✅ Giá trị trung bình của dãy là: {kq:.2f}")
        else:
            print("⚠️ Bạn chưa nhập số nào!")
    except ValueError:
        print("❌ Lỗi: Dãy nhập vào phải hoàn toàn là số!")