"""图书业务逻辑：实现图书查询、添加、修改功能"""
from book_module.book import Book

# 模拟数据库：存储图书对象列表
book_database = []

def add_book(book_info):
    """添加图书：book_info为字典类型，包含图书所有属性"""
    # 验证ISBN唯一性
    for book in book_database:
        if book.isbn == book_info["isbn"]:
            return False, "ISBN已存在，添加失败"
    # 创建图书对象并添加到数据库
    new_book = Book(
        book_id=book_info["book_id"],
        book_name=book_info["book_name"],
        author=book_info["author"],
        isbn=book_info["isbn"],
        category_id=book_info["category_id"],
        stock=book_info["stock"],
        publisher=book_info["publisher"]
    )
    book_database.append(new_book)
    return True, "添加成功"

def query_book(query_condition):
    """查询图书：query_condition为字典，支持书名、作者、ISBN、分类ID查询"""
    result = []
    for book in book_database:
        # 匹配查询条件（满足任一条件即返回）
        match = False
        if "book_name" in query_condition and query_condition["book_name"] in book.book_name:
            match = True
        elif "author" in query_condition and query_condition["author"] in book.author:
            match = True
        elif "isbn" in query_condition and query_condition["isbn"] == book.isbn:
            match = True
        elif "category_id" in query_condition and query_condition["category_id"] == book.category_id:
            match = True
        if match:
            result.append(book.to_dict())
    return result