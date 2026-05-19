print("--- BLOOD DONOR SCREENING SYSTEM ---")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra điều kiện hiến máu 
if donor_age >= 18 and donor_weight >= 50 : 
    print("Result: ELIGIBLE. Please procced to the blood donation room.")
else: 
    print("Result: NOT ELIGIBLE. Thank you for you interest. ")   

# lỗi sai ở đâu là sai toán tử logic 
# phải thay việc sử dụng or bằng việc sử dụng and thì khi cả 2 điều kiện thỏa mãn thì mới có thể đúng được 
