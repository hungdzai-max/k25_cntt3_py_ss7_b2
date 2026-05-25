# 1. Dữ liệu đầu vào ban đầu
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# 2. SỬA LỖI: Tách chuỗi bằng đúng dấu "|" thay vì dấu "-"
# Đồng thời gán kết quả vào biến "parts"
parts = transaction.split("|")

# 3. SỬA LỖI: Lấy đúng vị trí (index) và làm sạch (.strip()), định dạng lại từng phần
name = parts[0].strip().title()       # Index 0: Tên học viên -> Viết hoa chữ cái đầu
course = parts[1].strip().upper()     # Index 1: Mã khóa học -> Viết hoa toàn bộ
amount_str = parts[2].strip()         # Index 2: Số tiền (vẫn đang là chuỗi)
status = parts[3].strip().upper()     # Index 3: Trạng thái -> Viết hoa toàn bộ

# 4. SỬA LỖI: Chuyển số tiền từ chuỗi sang số nguyên để định dạng dấu phẩy hàng nghìn
amount_number = int(amount_str)
amount_formatted = f"{amount_number:,} VND"

# 5. In báo cáo chuẩn đầu ra
print("Học viên:", name)
print("Khóa học:", course)
print("Số tiền:", amount_formatted)
print("Trạng thái:", status)
