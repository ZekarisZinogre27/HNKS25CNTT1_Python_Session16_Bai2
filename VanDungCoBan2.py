# Code cũ
# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]

# Hàm tạo và cập nhật đơn thuốc cho ngày mới
def update_prescription(old_prescription):
    # Lập trình viên cố gắng sao chép đơn thuốc sang ngày mới
    new_prescription = old_prescription
    # Cố gắng đổi tên thuốc ở vị trí đầu tiên (index 0) từ Panadol thành Paracetamol
    new_prescription[0].replace("Panadol", "Paracetamol")
    # Thêm thuốc mới cho ngày hôm nay
    new_prescription.append("Oresol")
    return new_prescription
    
# Hệ thống chạy cấp thuốc cho ngày hôm nay
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)

"""
1. yesterday_prescription bị thay đổi ngoài ý muốn vì: Bản chất của phép gán
new_prescription = old_prescription trong Python không phải là tạo ra một danh sách mới, mà là gán thêm
alias cùng trỏ vào một vùng nhớ chứa danh sách gốc. Lúc này, cả hai biến yesterday_prescription và new_prescription
đều dùng chung một bộ nhớ duy nhất.
Do đó, khi gọi lệnh new_prescription.append("Oresol"), hệ thống đang in trực tiếp vào danh sách gốc.

2. Các cách tạo ra một "bản sao" (copy) độc lập cho List
Để tạo ra một danh sách mới hoàn toàn nằm ở vùng nhớ độc lập, không làm ảnh hưởng tới danh sách cũ, ta có thể áp dụng các cách sau:
    + Cách 1 (Dùng kỹ thuật Slicing): new_prescription = old_prescription[:]
    + Cách 2 (Dùng hàm khởi tạo list()): new_prescription = list(old_prescription)

3. Lệnh .replace() không có tác dụng vì tương tự như các hàm xử lý chuỗi khác, phương thức .replace() của
kiểu dữ liệu String mang tính chất bất biến.
Lệnh new_prescription[0].replace("Panadol", "Paracetamol") chỉ lấy giá trị tại index 0 ra, xử lý và tạo ra
một chuỗi mới "Paracetamol" rồi ngay lập tức... biến mất vì không được lưu trữ.
Phần tử nằm tại vị trí index 0 trong danh sách vẫn tiếp tục trỏ về chuỗi "Panadol" ban đầu.

4. Cú pháp sửa đổi để cập nhật phần tử trong List
Để thay đổi giá trị của một phần tử tại một vị trí xác định trong List, chúng ta phải dùng toán tử gán trực tiếp vào chỉ số (index) đó của danh sách.
"""

# Code mới
# Danh sách thuốc ngày hôm qua (Lịch sử bệnh án cần giữ nguyên)
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]
# Hàm tạo và cập nhật đơn thuốc cho ngày mới (Đã khắc phục lỗi)
def update_prescription(old_prescription):
    new_prescription = list(old_prescription)
    new_prescription[0] = new_prescription[0].replace("Panadol", "Paracetamol")
    new_prescription.append("Oresol")
    return new_prescription
today_prescription = update_prescription(yesterday_prescription)
print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)