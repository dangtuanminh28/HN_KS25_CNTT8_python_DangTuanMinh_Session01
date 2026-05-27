b = input("Nhập B\n")
print("Ok ấy", b)
new_b = int(b)
# Kiểm tra kiểu dữ liệu
print("Kiểm tra new", type(new_b))
print("Kiểm tra old", type(b))

# Trong python các giá trị mặc định là false
print(bool(0))        # Kết quả: False
print(bool(""))       # Kết quả: False
print(bool([]))       # Kết quả: False
print(bool(None))     # Kết quả: False

# Kiểm tra các trường hợp dễ nhầm thành True
print(bool(" "))      # Kết quả: True (vì có dấu cách)
print(bool("False"))  # Kết quả: True (vì là một chuỗi chữ)
print(bool([0]))      # Kết quả: True (vì list có phần tử)
my_age = 11
my_home = "Hà Nội"
# Nối chuỗi đơn giản hơn
message = f"Tôi năm nay{my_age}, Tôi tới từ{my_home}"

print(message)