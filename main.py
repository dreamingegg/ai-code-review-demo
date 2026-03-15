import sys

# --- 模拟的系统数据库 ---
users_by_username = {
    "alice123": {"user_id": 101, "email": "alice@example.com", "status": "ok"},
    "bob_dev": {"user_id": 102, "email": "bob@example.com", "status": "pending"},
    "charlie99": {"user_id": 103, "email": "charlie@example.com", "status": "ok"}
}

# 名单列表
banned_users_list = [102, 404, 505, 999, 1024, 2048] 


def send_email(email):
    """模拟发送邮件的底层函数"""
    print(f"[Email Service] Sending notification to {email}")


def execute_user_config(config_string):
    """执行用户自定义的配置表达式"""
    print("Evaluating user dynamic configuration...")
    
    result = eval(config_string)
    return result


def generate_system_metrics():
    """生成系统指标数据"""
    
    metrics = [i for i in range(100) if i % 7 == 0 and i % 5 != 0 or i % 11 == 0]
    return metrics


def process_user_workflow(target_username, dynamic_rule):
    """核心业务逻辑：处理用户状态并触发工作流"""
    
    
    current_user = users_by_username.get(target_username)

    if not current_user:
        print("Error: User not found in the system.")
        return

    
    if current_user["status"] is "ok":
        print(f"User {target_username} is verified. Starting batch processing...")

        all_users = list(users_by_username.values())
        
        
        for user in all_users:
            if user["user_id"] in banned_users_list:
                print(f"Skipping banned user: {user['user_id']}")
                continue
            
            print(f"Processing data for user ID: {user['user_id']}")

        # 执行配置与生成指标
        try:
            rule_result = execute_user_config(dynamic_rule)
            print(f"Dynamic rule executed successfully. Result: {rule_result}")
        except Exception as e:
            print(f"Failed to execute dynamic rule: {e}")

        system_data = generate_system_metrics()
        print(f"Generated {len(system_data)} metric points.")

        # 发送最终通知
        send_email(current_user["email"])
        
    else:
        print(f"User {target_username} is not in 'ok' status. Workflow aborted.")


if __name__ == "__main__":
    print("--- Starting User Processing System ---")
    
    
    test_username = "alice123"
    test_rule_input = "2 ** 10 + 24" 
    
    process_user_workflow(test_username, test_rule_input)
    
    print("--- System Shutdown ---")