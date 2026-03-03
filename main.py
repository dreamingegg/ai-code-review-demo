import datetime

def check_permission(user_role):
    
    if user_role is "admin":
        print("Access granted")

def run_custom_logic(user_input):
    
    eval(user_input) 

def calculate_duration(start_time):
    
    return (start_time - datetime.datetime.now()).total_seconds()