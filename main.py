import random as r
import json
caractere = "qwertzuiopasdfghjklyxcvbnmQWERTZUIOPASDFGHJKLYXCVBNM1234567890"


class Book:
    list_ISBN = []
    def __init__(self, title, author):
        self.title = title
        self.author = author
        selection = r.choices(caractere, k=r.randint(10,15))
        while selection in Book.list_ISBN:
            selection = r.choices(caractere, k=r.randint(10,15))
        Book.list_ISBN.append("".join(selection))
        self.ISBN = "".join(selection)
        self.louer=False
    def isrent(self):
        if self.louer:
            self.louer = False
        else:
            self.louer = True

    def __eq__(self, other):
        return self.ISBN == other.ISBN
    def __repr__(self):
        return f"{self.title} - {self.author} - {self.ISBN}"
    def __str__(self):
        return f"{self.title} by {self.author} code : {self.ISBN} and louer : {self.louer}"

class Membre:
    list_ID=[]
    def __init__(self, nom):
        self.nom = nom
        selection = r.choices(caractere, k=r.randint(4,5))
        while selection in Membre.list_ID:
            selection = r.choices(caractere, k=r.randint(4,5))
        self.ID = "".join(selection)
        self.emprunts = []
    def can_rent(self):
        return len(self.emprunts) < 3
    def receive_book(self, book):
        self.emprunts.append({"title": book.title, "author": book.author, "ISBN": book.ISBN, "rent" : book.louer})
        print(self.nom,"rented",book)
        print(book)
        print(self.emprunts)
    def has_book(self, book):
        return book in self.emprunts
    def __str__(self):
        return f"{self.nom}, {self.ID}, {self.emprunts}"
class Library:
    def __init__(self, nom):
        self.nom = nom
        self.books_dic = {}
        self.members_dic = {}
    def add_book(self, book):
        self.load_book()
        self.books_dic[book.ISBN] = book
        self.save_book()
    def load_book(self):
        try:
            with open("books.json", "r") as file:
                data = json.load(file)
                for isbn, info in data.items():
                    b=Book(info["title"], info["author"])
                    b.ISBN = isbn
                    b.louer = info["rent"]
                    self.books_dic[isbn] = b
        except FileNotFoundError:
            with open("books.json", "w") as file:
                json.dump({}, file, indent=4)
    def save_book(self):
        data_to_load = {ISBN:{"title" : info.title, "author" : info.author, "rent" : info.louer} for ISBN, info in self.books_dic.items()}
        with open("books.json", "w") as file:
            json.dump(data_to_load, file, indent=4)
    def find_book(self, title):
        self.load_book()
        for book in self.books_dic.values():
            if book.title.lower() == title.lower() and book.louer is False:
                print(book)
                return book
        return None
    def find_book_to_return(self, member,title):
        self.load_book()
        for i,book in enumerate(member.emprunts):
                if book["title"].lower() == title.lower():
                    b = [i, self.books_dic[book["ISBN"]]]
                    return b
        return None
    def rent_book(self, member_ID, title):
        self.member_load()
        member = self.find_member(member_ID)
        if not member.can_rent():
            print(member)
            print("Member has already rented 3 books")
            return
        book_to_rent=self.find_book(title)
        if book_to_rent:
            book_to_rent.isrent()
            member.receive_book(book_to_rent)
            self.books_dic[book_to_rent.ISBN].louer = book_to_rent.louer

        else:
            print("Book not found or already rented")
        self.save_book()
        self.save_members()
    def return_books(self, member_ID, title):
        self.load_book()
        member = self.find_member(member_ID)
        book_to_return = self.find_book_to_return(member, title)
        if book_to_return:
            book_to_return[1].isrent()
            print(book_to_return)
            member.emprunts.pop(book_to_return[0])
            print(book_to_return[0])
            print(member.emprunts)
            self.save_book()
            self.save_members()
    def add_member(self, member):
        self.member_load()
        self.members_dic[member.ID] = member
        self.save_members()
    def find_member(self, member_ID):
        self.member_load()
        try:
            member = self.members_dic[member_ID]
            print(member)
            return member
        except KeyError:
            print("Member not found")
            return
    def member_load(self):
        try:
            with open("members.json", "r") as file:
                data=json.load(file)
                for id, info in data.items():
                    m=Membre(info["nom"])
                    m.ID=id
                    m.emprunts = info["emprunt"]
                    self.members_dic[id] = m
        except FileNotFoundError:
            with open("members.json", "w") as file:
                json.dump(self.members_dic, file, indent=4)
    def save_members(self):
        with open("members.json", "w") as file:
            data_to_load = {id: {"nom": info.nom, "emprunt": info.emprunts} for id, info in self.members_dic.items()}
            json.dump(data_to_load, file, indent=4)
    def __str__(self):
        return f"{self.books_dic}"
    def __len__(self):
        return len(self.books_dic)

library = Library("Library")
print(len(library))
library.rent_book("sZCLN","kingdom")

library.return_books("sZCLN","kingdom")
