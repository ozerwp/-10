class Book:
    """图书模型类"""
    
    def __init__(self, isbn, title, author, publisher, total_copies=1):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.publisher = publisher
        self.total_copies = total_copies
        self.available_copies = total_copies
    
    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn})"
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            'isbn': self.isbn,
            'title': self.title,
            'author': self.author,
            'publisher': self.publisher,
            'total_copies': self.total_copies,
            'available_copies': self.available_copies
        }
