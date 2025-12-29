class User:
    """用户模型类"""
    
    def __init__(self, user_id, name, email, role='user'):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.role = role  # 'user' 或 'admin'
        self.borrowed_books = []
    
    def __str__(self):
        return f"{self.name} ({self.email}) - {self.role}"
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'borrowed_books': self.borrowed_books
        }
