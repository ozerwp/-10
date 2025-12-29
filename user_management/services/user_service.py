from user_management.repositories.user_repository import UserRepository
from user_management.models.user import User

class UserService:
    """用户服务类，负责处理用户相关的业务逻辑"""
    
    def __init__(self, user_repo):
        self.user_repo = user_repo
    
    def add_user(self, user_id, name, email, role='user'):
        """添加用户"""
        user = User(user_id, name, email, role)
        self.user_repo.add_user(user)
        return user
    
    def get_user_info(self, user_id):
        """获取用户信息"""
        return self.user_repo.get_user_by_id(user_id)
    
    def get_all_users(self):
        """获取所有用户"""
        return self.user_repo.get_all_users()
    
    def update_user_role(self, user_id, role):
        """更新用户角色"""
        if role not in ['user', 'admin']:
            raise ValueError(f"无效的角色: {role}")
        return self.user_repo.update_user(user_id, role=role)
    
    def get_user_borrowed_books(self, user_id):
        """获取用户借阅的图书"""
        user = self.user_repo.get_user_by_id(user_id)
        return user.borrowed_books
