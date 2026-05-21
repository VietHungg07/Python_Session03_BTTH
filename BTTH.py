while True:
# Nhập số lượng nhân viên
    count = int(input("Nhập số lượng nhân viên: "))

# nhập thông tin nhân viên
    for i in range(1, count + 1):
        print("Nhân viên", i)
        name = input("Tên nhân viên: ")
        day_work = int(input("Số ngày đi làm: "))

# Hiển thị
        print("Thông tin nhân viên:")
        print("Tên:", name)
        print("Số ngày đi làm:", day_work)

        # Đánh giá chuyên cần
        if day_work < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")

# Hỏi tiếp tục hay kết thúc
    question = input("Tiếp tục chương trình? (y/n): ")

    # Nếu nhập n thì thoát chương trình
    if question == "n":
        print("Kết thúc chương trình")
        exit()