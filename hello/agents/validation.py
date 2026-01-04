class ValidationAgent:
    """数据验证Agent，用于验证用户输入数据的合法性"""
    
    @staticmethod
    def validate_email(email):
        """验证邮箱格式"""
        if not email:
            return False, "Email cannot be empty"
        
        if '@' not in email:
            return False, "Email must contain '@'"
        
        if '.' not in email.split('@')[-1]:
            return False, "Email must have a valid domain"
        
        return True, "Valid email"
    
    @staticmethod
    def validate_name(name):
        """验证姓名"""
        if not name:
            return False, "Name cannot be empty"
        
        if len(name) < 2:
            return False, "Name must be at least 2 characters long"
        
        if len(name) > 50:
            return False, "Name cannot be longer than 50 characters"
        
        return True, "Valid name"
    
    @staticmethod
    def validate_phone(phone):
        """验证电话号码"""
        if not phone:
            return False, "Phone cannot be empty"
        
        # 简单验证：只允许数字、空格和连字符
        import re
        if not re.match(r'^[0-9\s\-+()]+$', phone):
            return False, "Phone can only contain numbers, spaces, hyphens, plus signs and parentheses"
        
        if len(phone) < 7:
            return False, "Phone must be at least 7 characters long"
        
        if len(phone) > 20:
            return False, "Phone cannot be longer than 20 characters"
        
        return True, "Valid phone"
    
    @staticmethod
    def validate_user_data(name, email, phone):
        """验证完整的用户数据"""
        # 验证姓名
        name_valid, name_msg = ValidationAgent.validate_name(name)
        if not name_valid:
            return False, name_msg
        
        # 验证邮箱
        email_valid, email_msg = ValidationAgent.validate_email(email)
        if not email_valid:
            return False, email_msg
        
        # 验证电话
        phone_valid, phone_msg = ValidationAgent.validate_phone(phone)
        if not phone_valid:
            return False, phone_msg
        
        return True, "All fields are valid"