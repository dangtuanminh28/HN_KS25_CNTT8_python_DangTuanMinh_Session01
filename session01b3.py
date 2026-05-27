'''
Phân tích
Input 
    name_patient (họ tên bệnh nhân) kiểu str(chuỗi)
    medical_id   (mã bệnh án) kiểu str(chuỗi)
    department   (khoa, phòng khám) str(chuỗi)
Output
    Hiển thị tiêu đề theo:
    Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]

Giải pháp
Dùng input() để nhận 3 thông tin
Dùng f-string để nối chuỗi định dạng

Các bước thực hiện
1. Hiển thị chào mừng hệ thống
2. Yêu cầu nhập họ tên lưu vào name_patient
3. Yêu cầu nhập mã bệnh án lưu vào medical_id
4. Yêu cầu nhập khoa, phòng khám lưu vào department
5. In ra kết quả theo đúng định dạng
'''
print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')

name_patient = input('Nhập tên bệnh nhân: ')
medical_id = input('Nhập mã bệnh án (Ví dụ: BN1024): ')
department = input('Nhập khoa/phòng khám chỉ định: ')

print(f"""
      --- PHIẾU KHÁM BỆNH ---
        
      Tiếp nhận bệnh nhân thành công!
      
      Bệnh nhân: {name_patient} - Mã BA: {medical_id} - Chuyển tới: {department}
      """)

print(f"Bệnh nhân: {name_patient} - Mã BA: {medical_id} - Chuyển tới: {department}")
