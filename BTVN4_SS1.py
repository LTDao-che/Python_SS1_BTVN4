import random

print(" -- HỆ THỐNG TIEP NHẬN BỆNH NHÂN --- ")
temperature = float(input('Nhập Nhiệt độ cơ thể : '))
heart_rate = int(input('Nhập Nhịp tim: '))
id_patient = 'BN' + str(random.randint(100,999))


print("\n--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU")
print("Mã bệnh nhân:", id_patient)
print("Nhiệt độ cơ thể:", temperature, "độ C")
print("Kiểu dữ liệu hệ thống ghi nhận:", type(temperature))

print("Nhịp tim:", heart_rate, "nhịp/phút")
print("Kiểu dữ liệu hệ thống ghi nhận:", type(heart_rate))

print("\nThông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")