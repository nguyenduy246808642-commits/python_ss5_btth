quantity_employee = int(input("Nhập số lượng nhân viên: "))
for i in range(1, quantity_employee + 1):

    print(f"Nhân viên {i}")

    employee_name = input("Nhập tên nhân viên: ")

    working_day = int(input("Nhập số ngày làm: "))
    if working_day < 0 or working_day > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if working_day == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue

    print(f"{employee_name}:")
    
    for k in range(working_day):
        print("*", end="")
    print()

    if working_day >= 18:
        print("Làm việc chăm chỉ")
    elif working_day < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")