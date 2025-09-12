class book: 
  def _init_(self, title, author, pages):
        self.title = title
        self.author = author
        self._pages = pages  # encapsulated attribute
  def get_info(self):
        return f"'{self.title}' by {self.author}, {self._pages} pages"
Subclass (Inheritance & Polymorphism)
class EBook(Book):
    def _init_(self, title, author, pages, file_size):
        super()._init_(title, author, pages)
        self.file_size = file_size

    def get_info(self):
        return f"EBook: {super().get_info()}, File size: {self.file_size}MB"
