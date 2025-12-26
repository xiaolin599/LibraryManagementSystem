"""测试入口：验证图书模块功能"""
from book_module.book_service import add_book, query_book

def test_book_module():
    # 测试添加图书
    book1 = {
        "book_id": "B001",
        "book_name": "Python编程：从入门到实践",
        "author": "埃里克·马瑟斯",
        "isbn": "9787115428028",
        "category_id": 1,
        "stock": 10,
        "publisher": "人民邮电出版社"
    }
    success, msg = add_book(book1)
    print("添加图书1：", msg)  # 预期输出：添加成功

    # 测试添加重复ISBN图书
    book2 = {
        "book_id": "B002",
        "book_name": "Python编程：从入门到实践（第二版）",
        "author": "埃里克·马瑟斯",
        "isbn": "9787115428028",  # 与book1重复
        "category_id": 1,
        "stock": 8,
        "publisher": "人民邮电出版社"
    }
    success, msg = add_book(book2)
    print("添加图书2：", msg)  # 预期输出：ISBN已存在，添加失败

    # 测试查询图书（按书名查询）
    query_result = query_book({"book_name": "Python"})
    print("按书名查询结果：", query_result)

    # 测试查询图书（按作者查询）
    query_result = query_book({"author": "埃里克·马瑟斯"})
    print("按作者查询结果：", query_result)

if __name__ == "__main__":
    test_book_module()