''' 
print("- HỆ THỐNG NHẬP CHỈ SỐ SINH TÔN -")
name_patient = input("Nhập tên bệnh nhân: ")
weight = input("Nhập cân nặng bệnh nhân: ")
print("- KIỂM TRA DỮ LIỆU LƯU TRỮ ")
print("Bệnh nhân:", name_patient)
print("Cân nặng dã nhập", weight)

print("CẢNH BẢO Kiểu dữ liệu dang lưu là : ", type(weight))

Phân tích lỗi
 1. In ra dòng chữ hệ thống
 2. Gán tên biến name_patient
 3. Giả sử nhập 7.5 và hệ thống gán vào weight
 4. type(weight) kiểm tra weight sẽ trả về kiểu dữ liệu str(chuỗi) chứ không phải int(số thực)

 - Đặc điểm input(): luôn biến tất cả các dữ liệu nhận từ bàn phím thành str (chuỗi)
 - Nguyên nhân: do không ép kiểu (vd khi nhập số 7.5 hệ thống sẽ ko tính toàn mà để thành dạng str(chuỗi))
'''


# Sửa lại
print("- HỆ THỐNG NHẬP CHỈ SỐ SINH TÔN -")
name_patient = input("Nhập tên bệnh nhân: ")

weight = float(input("Nhập cân nặng bệnh nhân: "))

print("- KIỂM TRA DỮ LIỆU LƯU TRỮ ")
print("Bệnh nhân:", name_patient)
print("Cân nặng đã nhập:", weight)

print("CẢNH BÁO Kiểu dữ liệu đang lưu là : ", type(weight))