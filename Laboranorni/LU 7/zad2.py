class Bookshop:
    def __init__(self):
        self.atr = dict()
    def add_book(self, book_title):
        self.atr[book_title] = True
    def borrow(self, book_title):
        if book_title not in self.atr:
            print(f'{book_title} is not available!')
        else:
            self.atr.pop(book_title)
    def return_book(self, book_title):
        self.atr.update({book_title : True})
    def list_available_books(self):
        for i in self.atr:
            print(i)
atr = dict()
newBook = Bookshop()
newBook.add_book('After')
newBook.add_book('Emilly in paris')
newBook.add_book('Sleeping beauty')
newBook.borrow('After')
newBook.borrow('Do you have this book?')
newBook.return_book('Milestones')
newBook.list_available_books()


