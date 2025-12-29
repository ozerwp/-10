from book_management.repositories.book_repository import BookRepository
from user_management.repositories.user_repository import UserRepository
from book_management.models.book import Book

class BookService:
    """图书服务类，负责处理图书相关的业务逻辑"""
    
    def __init__(self, book_repo, user_repo):
        self.book_repo = book_repo
        self.user_repo = user_repo
    
    def add_book(self, isbn, title, author, publisher, total_copies=1):
        """添加图书"""
        book = Book(isbn, title, author, publisher, total_copies)
        self.book_repo.add_book(book)
        return book
    
    def borrow_book(self, user_id, isbn):
        """借阅图书"""
        # 获取用户
        user = self.user_repo.get_user_by_id(user_id)
        
        # 获取图书
        book = self.book_repo.get_book_by_isbn(isbn)
        
        # 检查图书是否可借
        if book.available_copies <= 0:
            raise ValueError(f"图书 {book.title} 已无可用副本")
        
        # 更新图书状态
        book.available_copies -= 1
        
        # 更新用户借阅记录
        user.borrowed_books.append(isbn)
        
        return book
    
    def return_book(self, user_id, isbn):
        """归还图书"""
        # 获取用户
        user = self.user_repo.get_user_by_id(user_id)
        
        # 获取图书（先检查图书是否存在）
        book = self.book_repo.get_book_by_isbn(isbn)
        
        # 检查用户是否借阅了该图书
        if isbn not in user.borrowed_books:
            raise ValueError(f"用户 {user.name} 未借阅图书ISBN {isbn}")
        
        # 更新图书状态
        book.available_copies += 1
        
        # 更新用户借阅记录
        user.borrowed_books.remove(isbn)
        
        return book
    
    def get_book_info(self, isbn):
        """获取图书信息"""
        return self.book_repo.get_book_by_isbn(isbn)
    
    def get_all_books(self):
        """获取所有图书"""
        return self.book_repo.get_all_books()
    
    def search_books(self, keyword):
        """根据关键字搜索图书"""
        all_books = self.book_repo.get_all_books()
        keyword = keyword.lower()
        return [book for book in all_books if 
                keyword in book.title.lower() or 
                keyword in book.author.lower() or 
                keyword in book.isbn.lower()]
