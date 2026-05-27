'''
Phân tích lỗi
-print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ');
name_patient = input('Nhập tên bệnh nhân: ');
age = int(input('Mời bạn nhập tuổi: '));
symptom = input('Mời bạn nhập triệu chứng bênh: ');
print(' -PHIẾU KHÁM BỆNH - -');
print ('Tên bệnh nhân:', symptom);
print('Tuối:', name_patient);
print ('Triệu chứng:', age);

 Do tên bệnh nhân in ra symptom (triệu chứng)
 Tuổi thì in name_patient (tên bệnh nhân)
 Triệu chứng in ra age (tuổi)
 Python ko cần dấu ;
'''

# Sửa lại
print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print('\n--- PHIẾU KHÁM BỆNH ---')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)