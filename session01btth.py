p_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
date = int(input("Nhập năm sinh: "))
phone = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symthoms = input("Nhập triệu chứng ban đầu: ")
fee = float(input("Nhập số chi phí khám: "))

id = f"NV{date}001"

message = f"""
--- THẺ BỆNH NHÂN ---
Mã BN       : {id}

Tên         : {gender}
Năm sinh    : {date}
Điện thoại  : {phone}
Email       : {email}
Triệu chứng : {symthoms}
Chi phí     : {fee} VND
"""
print(message)