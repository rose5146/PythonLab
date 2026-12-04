class Publisher:
    def __init__(self, pub_id, pub_name):
        self.pub_id = pub_id
        self.pub_name = pub_name

    def display(self):
        print("Publisher ID   :", self.pub_id)
        print("Publisher Name :", self.pub_name)


class Book(Publisher):
    def __init__(self, pub_id, pub_name, title, author):
        Publisher.__init__(self, pub_id, pub_name)
        self.title = title
        self.author = author

    def display(self):
        Publisher.display(self)
        print("Title          :", self.title)
        print("Author         :", self.author)


class Python(Book):
    def __init__(self, pub_id, pub_name, title, author, price, no_of_pages):
        Book.__init__(self, pub_id, pub_name, title, author)
        self.price = price
        self.no_of_pages = no_of_pages

    def display(self):
        Book.display(self)
        print("Price          :", self.price)
        print("No. of pages   :", self.no_of_pages)

b = Python(101, "O'Reilly", "Learning Python", "Mark Lutz", 899.0, 1600)
b.display()
