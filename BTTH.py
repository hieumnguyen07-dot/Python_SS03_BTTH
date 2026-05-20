while True:
    so_luong_nhan_vien = int(input("Nhập số lượng nhân viên: "))
    print()

    for i in range(1, so_luong_nhan_vien + 1):
        print(f"Nhân viên {i}")
        
        name = input("Tên nhân viên: ")
        number_of_working_days = int(input("Số ngày đi làm: "))

        print("Thông tin nhân viên:")
        print(f"Tên: {name}")
        print(f"Số ngày đi làm: {number_of_working_days}")

        if number_of_working_days < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")          
        print()

    tiep_tuc = input("Tiếp tục chương trình? (y/n): ")
    print()  # Dòng trống theo mẫu
    
    if tiep_tuc == "n":
        print("Chương trình kết thúc")
        break