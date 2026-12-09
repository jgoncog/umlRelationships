class Publication:

    def __init__(self, title, author):
        self._title = title
        self._author = author

    @property
    def title(self):
        return self.title

    @property
    def author(self):
        return self.author

    @title.setter
    def title(self, value):
        self._title = value

    @author.setter
    def author(self, value):
        self._author = value

    def display_info(self):
        print(f"Title: {self._title}")
        print(f"Author: {self._author}")

class Book(Publication):

    def __init__(self, title, author, number_of_pages):
        super().__init__(title, author)
        self._number_of_pages = number_of_pages

    @property
    def number_of_pages(self):
        return self._number_of_pages

    @number_of_pages.setter
    def number_of_pages(self, value):
        if value < 0:
            print("Number of pages cannot be negative. Setting to 0.")
            self._number_of_pages = 0
        else:
            self._number_of_pages = value

    def display_info(self):
        super().display_info()
        print(f"Number of Pages: {self._number_of_pages}")

class Magazine(Publication):
    
    def __init__(self, title, author, issue_number):
        super().__init__(title, author)
        self._issue_number = issue_number

    @property
    def issue_number(self):
        return self._issue_number

    @issue_number.setter
    def issue_number(self, value):
        if value < 0:
            print("Issue number cannot be negative. Setting to 0.")
            self._issue_number = 0
        else:
            self._issue_number = value

    def display_info(self):
        super().display_info()
        print(f"Issue Number: {self._issue_number}")

pub1 = Publication("Journal of Experimental Psychology", "Ratchiff R. & Van Dongen, H.")
book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
mag1 = Magazine("National Geographic", "Various Authors", 202)

print("Publication Info:")
pub1.display_info()

print("\nBook Info:")
book1.number_of_pages = -310
book1.display_info()
print(book1.number_of_pages)

print("\nMagazine Info:")
mag1.display_info()
print(mag1.issue_number)