'''
Phân tích
Input 
    patient_id (mã bệnh nhân) kiểu str(chuỗi)
    temperature (nhiệt độ cơ thể) kiểu str(chuỗi)
    heart_rate (nhịp tim) kiểu str(chuỗi)
Output
    patient_id (mã bệnh nhân) kiểu str(chuỗi)
    temperature (nhiệt độ cơ thể) kiểu float(số thực)
    heart_rate (nhịp tim) kiểu int(sô nguyên)

Giải pháp 1: ép kiểu trực tiếp
 Ép kiểu ngay khi người dùng nhập dữ liệu bằng cách lồng hàm float() và int() ra ngoài hàm input()
- Tối ưu hơn, lưu thẳng vào biến chính
- Rất ngắn gọn code 
- Khó biết rõ lỗi ở đâu khi nhập sai số

Giải pháp 2: ép kiểu gián tiếp
 Nhận dữ liệu dạng chuỗi trước và lưu vào một biến tạm rồi mới dùng dòng lệnh tiếp để ép kiểu và gán vào biến chính
- Tốn bộ nhớ hơn vì phải tạo thêm biến tạm để giữ chuỗi ban đầu
- Code dài dễ gây hiểu lầm
- Dễ kiểm tra code hơn

--> Dùng giải pháp 1
'''

print("- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN -")

patient_id = input("Nhập mã bệnh nhân (Ví dụ: BN999): ")
temperature = float(input("Nhập nhiệt độ cơ thể (°C): ")) 
heart_rate = int(input("Nhập nhịp tim (nhịp/phút): "))

print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ---")
print(f"Mã bệnh nhân: {patient_id}")

print(f"Nhiệt độ cơ thể: {temperature} độ C")
print("-> Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))

print(f"Nhịp tim: {heart_rate} nhịp/phút")
print("-> Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))

print("----------------------------------------------------------------\n")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")
