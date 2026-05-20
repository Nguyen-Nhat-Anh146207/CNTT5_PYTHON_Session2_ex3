# input: Họ tên bệnh nhân:string ; Tuổi bệnh nhân: int
# output: - hợp lệ:  Họ tên; Tuổi; Kết quả 
#         - không hợp lệ : Không in phiếu khám; Hiển thị cảnh báo ; Kết thúc 
# giải pháp
# Nhập dữ liệu: Nhập tên; Nhập tuổi
# Kiểm tra lỗi
# Nếu: tên rỗng,  tuổi ngoài phạm vi 0 đến 150 -> lỗi và dừng chương trình.
# Phân luồng: Dùng:if - elif - else
# In phiếu khám : Nếu dữ liệu hợp lệ:in thông tin bệnh nhân và kết quả phân luồng
# thiết kế thuật toán 
# Bắt đầu chương trình

# Nhập tên bệnh nhân
# Nhập tuổi bệnh nhân

# IF tên rỗng hoặc chỉ chứa khoảng trắng
#   In lỗi và Kết thúc chương trình

# ELIF tuổi < 0 hoặc tuổi > 150
#    In lỗi và  Kết thúc chương trình

# ELSE IF tuổi < 6
#       classification = "ƯU TIÊN: Bệnh nhi"

#   ELIF tuổi >= 80
#       classification = "ƯU TIÊN: Người cao tuổi"

#   ELSE     classification = "KHÁM THƯỜNG"


print("===== GOLDEN HEALTH CLINIC =====")
print("Electronic Medical Record System")
# Nhập dữ liệu
patient_name = input("Enter patient's full name: ")
patient_age = int(input("Enter patient's age: "))

# Kiểm tra tên rỗng hoặc 
if patient_name.strip() == "":
    print("LỖI : Tên không để trống")

# Kiểm tra tuổi phi logic
elif patient_age < 0 or patient_age > 150:
    print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")

else:
# Bệnh nhi
    if patient_age < 6:
        classification = ("PRIORITY: Bệnh nhi - Chuyển thẳng phòng khám Nhi")

# Người cao tuổi
    elif patient_age >= 80:
        classification = (  "PRIORITY: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa.")

# Khám thường
    else:
        classification = (
            "NORMAL CHECKUP: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh " )

    print("\n===== ELECTRONIC MEDICAL TICKET =====")
    print(f"Patient Name : {patient_name}")
    print(f"Patient Age  : {patient_age}")
    print(f"Classification: {classification}")