"""图书类：定义图书属性和基础方法"""
class Book:
    def __init__(self, book_id, book_name, author, isbn, category_id, stock, publisher):
        # 图书ID
        self.book_id = book_id
        # 书名
        self.book_name = book_name
        # 作者
        self.author = author
        # ISBN号
        self.isbn = isbn
        # 分类ID（关联分类表）
        self.category_id = category_id
        # 库存数量
        self.stock = stock
        # 出版社
        self.publisher = publisher

    def update_stock(self, change_num):
        """更新库存：change_num为正数增加库存，负数减少库存"""
        if self.stock + change_num >= 0:
            self.stock += change_num
            return True, self.stock
        else:
            return False, self.stock

    def to_dict(self):
        """将图书对象转换为字典，便于接口返回"""
        return {
            "book_id": self.book_id,
            "book_name": self.book_name,
            "author": self.author,
            "isbn": self.isbn,
            "category_id": self.category_id,
            "stock": self.stock,
            "publisher": self.publisher
        }