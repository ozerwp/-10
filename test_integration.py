import pytest
from book_management.repositories.book_repository import BookRepository
from user_management.repositories.user_repository import UserRepository
from book_management.services.book_service import BookService
from user_management.services.user_service import UserService

class TestIntegration:
    """集成测试类，测试图书管理和用户管理模块的集成功能"""
    
    def setup_method(self):
        """测试前的准备工作"""
        # 创建仓库实例
        self.book_repo = BookRepository()
        self.user_repo = UserRepository()
        
        # 创建服务实例
        self.book_service = BookService(self.book_repo, self.user_repo)
        self.user_service = UserService(self.user_repo)
        
        # 初始化测试数据
        # 添加测试用户
        self.user_service.add_user("user1", "张三", "zhangsan@example.com")
        self.user_service.add_user("user2", "李四", "lisi@example.com", "admin")
        
        # 添加测试图书
        self.book_service.add_book("9787115546081", "Python编程从入门到实践", "Eric Matthes", "人民邮电出版社", 3)
        self.book_service.add_book("9787111647800", "算法导论", "Thomas H.Cormen", "机械工业出版社", 2)
        self.book_service.add_book("9787115428028", "深入理解计算机系统", "Randal E.Bryant", "人民邮电出版社", 1)
    
    def test_borrow_return_book_flow(self):
        """测试完整的借阅和归还图书流程"""
        # 1. 用户借阅图书
        borrowed_book = self.book_service.borrow_book("user1", "9787115546081")
        
        # 验证图书状态更新
        assert borrowed_book.available_copies == 2
        
        # 验证用户借阅记录更新
        user = self.user_service.get_user_info("user1")
        assert "9787115546081" in user.borrowed_books
        
        # 2. 用户归还图书
        returned_book = self.book_service.return_book("user1", "9787115546081")
        
        # 验证图书状态更新
        assert returned_book.available_copies == 3
        
        # 验证用户借阅记录更新
        user = self.user_service.get_user_info("user1")
        assert "9787115546081" not in user.borrowed_books
    
    def test_borrow_nonexistent_book(self):
        """测试借阅不存在的图书"""
        with pytest.raises(ValueError, match="图书ISBN 9999999999999 不存在"):
            self.book_service.borrow_book("user1", "9999999999999")
    
    def test_borrow_unavailable_book(self):
        """测试借阅已无可用副本的图书"""
        # 先借完唯一的副本
        self.book_service.borrow_book("user1", "9787115428028")
        
        # 再尝试借阅，应该失败
        with pytest.raises(ValueError, match="图书 深入理解计算机系统 已无可用副本"):
            self.book_service.borrow_book("user2", "9787115428028")
    
    def test_return_nonexistent_book(self):
        """测试归还不存在的图书"""
        with pytest.raises(ValueError, match="图书ISBN 9999999999999 不存在"):
            self.book_service.return_book("user1", "9999999999999")
    
    def test_return_not_borrowed_book(self):
        """测试归还未借阅的图书"""
        with pytest.raises(ValueError, match="用户 张三 未借阅图书ISBN 9787111647800"):
            self.book_service.return_book("user1", "9787111647800")
    
    def test_search_books(self):
        """测试图书搜索功能"""
        # 根据书名搜索
        result = self.book_service.search_books("Python")
        assert len(result) == 1
        assert result[0].title == "Python编程从入门到实践"
        
        # 根据作者搜索
        result = self.book_service.search_books("Eric")
        assert len(result) == 1
        assert result[0].author == "Eric Matthes"
        
        # 根据ISBN搜索
        result = self.book_service.search_books("9787111647800")
        assert len(result) == 1
        assert result[0].isbn == "9787111647800"
        
        # 搜索不存在的图书
        result = self.book_service.search_books("Java")
        assert len(result) == 0
    
    def test_user_borrowed_books(self):
        """测试获取用户借阅图书列表"""
        # 用户借阅两本图书
        self.book_service.borrow_book("user1", "9787115546081")
        self.book_service.borrow_book("user1", "9787111647800")
        
        # 获取用户借阅的图书
        borrowed_books = self.user_service.get_user_borrowed_books("user1")
        
        # 验证结果
        assert len(borrowed_books) == 2
        assert "9787115546081" in borrowed_books
        assert "9787111647800" in borrowed_books
    
    def test_multiple_users_borrow_same_book(self):
        """测试多个用户借阅同一本书"""
        # 用户1借阅图书
        self.book_service.borrow_book("user1", "9787115546081")
        
        # 用户2借阅同一本书
        self.book_service.borrow_book("user2", "9787115546081")
        
        # 验证图书可用副本数
        book = self.book_service.get_book_info("9787115546081")
        assert book.available_copies == 1
        
        # 验证两个用户都有借阅记录
        user1 = self.user_service.get_user_info("user1")
        user2 = self.user_service.get_user_info("user2")
        assert "9787115546081" in user1.borrowed_books
        assert "9787115546081" in user2.borrowed_books
    
    def test_complete_lifecycle(self):
        """测试完整的图书和用户生命周期"""
        # 1. 添加新用户
        self.user_service.add_user("user3", "王五", "wangwu@example.com")
        
        # 2. 添加新图书
        self.book_service.add_book("9787115496180", "流畅的Python", "Luciano Ramalho", "人民邮电出版社", 2)
        
        # 3. 用户借阅图书
        self.book_service.borrow_book("user3", "9787115496180")
        
        # 4. 验证借阅状态
        user3 = self.user_service.get_user_info("user3")
        assert "9787115496180" in user3.borrowed_books
        
        # 5. 用户归还图书
        self.book_service.return_book("user3", "9787115496180")
        
        # 6. 验证归还状态
        user3 = self.user_service.get_user_info("user3")
        assert "9787115496180" not in user3.borrowed_books
        
        # 7. 搜索图书
        result = self.book_service.search_books("流畅")
        assert len(result) == 1
