# Nhap so luong phieu
total_tickets_str = input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip()
# Kiem tra la chu so ko
if not total_tickets_str.isdigit():
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    total_tickets = int(total_tickets_str)
    
    if total_tickets <= 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
    else:
        # Bien dem so thu tu
        ticket_index = 1
        
        # Vong lap so luong dang ki phieu
        while ticket_index <= total_tickets:
            print(f"\n--- NHẬP DỮ LIỆU CHO PHIẾU THỨ {ticket_index}/{total_tickets} ---")
            raw_input = input("Nhập chuỗi đăng ký: ")
            

            cleaned_input = raw_input.strip()
            
            parts = cleaned_input.split("|")
            if len(parts) != 4:
                print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
                ticket_index = ticket_index + 1
                continue 
            
            
            raw_name = parts[0]
            raw_course = parts[1]
            raw_id = parts[2]
            raw_email = parts[3]
       
            cleaned_email = raw_email.strip().lower()  
            if "@" not in cleaned_email:
                print("Email không hợp lệ. Bỏ qua phiếu này")
                ticket_index = ticket_index + 1
                continue
                

            
            cleaned_id = raw_id.strip().upper() 
            if len(cleaned_id) < 5:
                print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
                ticket_index = ticket_index + 1
                continue
         
            student_name = " ".join(raw_name.split()).title()
            
            course_name = " ".join(raw_course.split()).title()
            
            course_words = course_name.split()
            course_code_suffix = "".join(course_words).upper()
            confirmation_code = f"{cleaned_id}_{course_code_suffix}"
    
            print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
            print(f"Học viên: {student_name}")
            print(f"Khóa học: {course_name}")
            print(f"Mã học viên: {cleaned_id}")
            print(f"Email: {cleaned_email}")
            print(f"Mã xác nhận: {confirmation_code}")
            print("=======================================")
    
            ticket_index = ticket_index + 1

print("\nChương trình kết thúc.")