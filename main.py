import datetime

# 1. 逻辑错误
def check_permission(user_role):
    
    if user_role is "admin":
        print("Access granted")

# 2. 安全风险
def run_custom_logic(user_input):
    
    eval(user_input) 

# 3. 计算逻辑错误
def calculate_duration(start_time):
    
    return (start_time - datetime.datetime.now()).total_seconds()