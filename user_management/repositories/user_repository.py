from user_management.models.user import User

class UserRepository:
    """用户仓库类，负责用户数据的存储和访问"""
    
    def __init__(self):
        self.users = {}
    
    def add_user(self, user):
        """添加用户"""
        if user.user_id in self.users:
            raise ValueError(f"用户ID {user.user_id} 已存在")
        self.users[user.user_id] = user
    
    def get_user_by_id(self, user_id):
        """根据用户ID获取用户"""
        if user_id not in self.users:
            raise ValueError(f"用户ID {user_id} 不存在")
        return self.users[user_id]
    
    def get_all_users(self):
        """获取所有用户"""
        return list(self.users.values())
    
    def update_user(self, user_id, **kwargs):
        """更新用户信息"""
        user = self.get_user_by_id(user_id)
        for key, value in kwargs.items():
            if hasattr(user, key):
                setattr(user, key, value)
        return user
    
    def delete_user(self, user_id):
        """删除用户"""
        if user_id not in self.users:
            raise ValueError(f"用户ID {user_id} 不存在")
        del self.users[user_id]
