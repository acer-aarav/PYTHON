class book:
    def __init__(self,book_id,title,author,quantity):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.quantity = quantity
    def display_info(self):
        print("book id",self.book_id)
        print("title",self.title)
        print("author",self.author)
        print("quantity",self.quantity)

book1 = book(745,'ramwalk','AARAV',24)
book2 = book(253,'arv','aarav',89)
book1.display_info()
print("---------------------")
book2.display_info()