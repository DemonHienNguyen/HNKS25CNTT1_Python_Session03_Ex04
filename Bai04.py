""" 
    Phân tích 

    input: 
        + Là số lượng nhân sự mới trong tháng này
    output:
        Thông báo cho người dùng nhập thành công
    + Giải pháp thứ nhất:
        - Dùng vòng lặp while True với break
            + Độ ngắn gọn: Rắt ngắn gọn
            + Độ Dễ hiểu: Khá dễ hiểu
    + Giải pháp thứ 2:
        - Dùng vòng lặp  while với có biến cờ được sử dụng
            + Độ ngắn gọn: Dài dòng hơn khi phải khai báo biến cờ
            + Độ dễ hiểu: Rất dễ hiểu

    -- Lựa chọn giải pháp 1:
        + Vì giải pháp này tối ưu cũng như sẽ sử dụng nhiều hơn trong Python

"""

print("-- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
while True:
    number_input = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if (number_input <= 0):
        print("[LỖI] Số lượng không hợp lệ ! Vui lòng nhập một con số lớn hơn 0")
        continue
    print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp pháp tài sản cho {number_input} nhân viên mới !")
    print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
    break



