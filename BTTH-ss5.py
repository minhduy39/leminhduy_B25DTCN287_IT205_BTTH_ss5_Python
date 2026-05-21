total_employees = int(input("Nhập số lượng nhân viên: "))

for employee_index in range(1, total_employees + 1):
    employee_name = input("Nhập tên nhân viên: ").strip()
    working_days = int(input("Nhập số ngày làm: "))
    
    if working_days < 0 or working_days > 22:
        print('Dữ liệu không hợp lệ')
        continue
        
    if working_days == 0:
        print('Nhân viên nghỉ toàn bộ tháng')
    else:
        print(f'{employee_name}: ', end='')
        for j in range(working_days):
            print('*', end='')
        print()  
        
        if working_days < 10:
            print('Làm việc ít')
        elif working_days >= 18:
            print('Làm việc chăm chỉ')
        else:
            print('Làm việc bình thường')
    print()        