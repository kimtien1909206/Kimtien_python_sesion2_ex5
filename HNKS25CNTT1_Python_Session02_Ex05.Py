patient_name = input( "Nhập họ và tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))
spo2_level = int(input("Nhập nồng độ oxy trong máu SpO2 (%): "))
heart_rate = int(input( "Nhập nhịp tim (nhịp/phút): "))
insurance = input("Có BHYT không? (yes/no): ")
if spo2_level < 90 or heart_rate > 120:
    triage = "BÁO ĐỘNG ĐỎ - Cấp cứu khẩn cấp"
else:
    if (spo2_level >= 90 and spo2_level <= 95) or (heart_rate >= 100 and heart_rate <= 120):
        triage = "BÁO ĐỘNG VÀNG - Theo dõi sát"
    else:
        triage = "XANH - Khám thường"
if patient_age < 6 or patient_age >= 80:
    fee = 0
else:
    if insurance == "yes":
        fee = 250000
    else:
        fee = 500000
print("----- PHIẾU KHÁM BỆNH -----")
print("Họ và tên:", patient_name)
print("Tuổi:", patient_age)
print("SpO2:", spo2_level, "%")
print("Nhịp tim:", heart_rate, "nhịp/phút")
print("BHYT:", insurance)
print("Phân luồng:", triage)
print("Tạm ứng viện phí:", fee, "VNĐ")