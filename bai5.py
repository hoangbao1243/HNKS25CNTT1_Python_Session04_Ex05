tong_doanh_thu = 0
tong_hoa_don = 0
hoa_don_lon = 0

while True:
    tong_hoa_don += 1

    gia_tri = int(input(f"Khách hàng {tong_hoa_don} - Nhập giá trị hóa đơn: "))

    tong_doanh_thu += gia_tri

    if gia_tri >= 1000000:
        hoa_don_lon += 1

    tiep_tuc = input("Có muốn nhập tiếp không? (C/K): ")

    if tiep_tuc.lower() == "k":
        break

if tong_hoa_don > 0:
    ty_le = (hoa_don_lon / tong_hoa_don) * 100
else:
    ty_le = 0

print("\n--- BAO CAO DOANH THU CUOI NGAY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {tong_hoa_don} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {tong_doanh_thu:,} VND.")
print(f"Số hóa đơn lớn (≥ 1,000,000 VND): {hoa_don_lon} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {ty_le}% trên tổng số đơn hàng.")