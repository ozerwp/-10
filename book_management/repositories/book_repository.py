from book_management.models.book import Book

class BookRepository:
    """图书仓库类，负责图书数据的存储和访问"""
    
    def __init__(self):
        self.books = {}
    
    def add_book(self, book):
        """添加图书"""
        if book.isbn in self.books:
            raise ValueError(f"图书ISBN {book.isbn} 已存在")
        self.books[book.isbn] = book
    
    def get_book_by_isbn(self, isbn):
        """根据ISBN获取图书"""
        if isbn not in self.books:
            raise ValueError(f"图书ISBN {isbn} 不存在")
        return self.books[isbn]
    
    def get_all_books(self):
        """获取所有图书"""
        return list(self.books.values())
    
    def update_book(self, isbn, **kwargs):
        """更新图书信息"""
        book = self.get_book_by_isbn(isbn)
        for key, value in kwargs.items():
            if hasattr(book, key):
                setattr(book, key, value)
        return book
    
    def delete_book(self, isbn):
        """删除图书"""
        if isbn not in self.books:
            raise ValueError(f"图书ISBN {isbn} 不存在")
        del self.books[isbn]
