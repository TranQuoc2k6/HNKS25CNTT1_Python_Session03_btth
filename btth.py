quantity_employee = int(input("Nhập số lượng nhân viên: "))
print()
for i in range(quantity_employee):
    employee_name = input(f"Nhập tên nhân viên {i+1}: ")
    work_day_number = int(input("Nhập số ngày đi làm: "))
    print()
    print("Thông tin nhân viên:")
    print(f"Tên: {employee_name}")
    print(f"Số ngày đi làm: {work_day_number}")
    print()
    if work_day_number < 20:
        print("Cần cải thiện chuyên cần")
    else:
        print("Nhân viên chuyên cần tốt")