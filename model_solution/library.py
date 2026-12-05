"""Example solution for the "Create your own classes" exercise: a small library."""


class Item:
    def __init__(self, title, year):
        self.title = title
        self.year = year

    def describe(self):
        return f"{self.title} ({self.year})"

    def minutes(self):
        return 0


class Book(Item):
    def __init__(self, title, year, author, pages):
        super().__init__(title, year)
        self.author = author
        self.pages = pages

    def describe(self):
        return f"Book:  {self.title} by {self.author}, {self.pages} pages"

    def minutes(self):
        return self.pages * 2  # about two minutes per page


class Movie(Item):
    def __init__(self, title, year, length):
        super().__init__(title, year)
        self.length = length

    def describe(self):
        return f"Movie: {self.title} ({self.year}), {self.length} min"

    def minutes(self):
        return self.length


class Library:
    def __init__(self, name):
        self.name = name
        self.items = []

    def add(self, item):
        self.items.append(item)

    def report(self):
        print(f"{self.name} ({len(self.items)} items)")
        for item in self.items:
            print(f"  {item.describe()}")
        hours = sum(item.minutes() for item in self.items) / 60
        print(f"Time to read and watch everything: {hours:.1f} hours")


def main():
    library = Library("City Library")
    library.add(Book("Dune", 1965, "Frank Herbert", 412))
    library.add(Movie("Arrival", 2016, 116))
    library.add(Book("Klara and the Sun", 2021, "Kazuo Ishiguro", 303))
    library.add(Movie("Spirited Away", 2001, 125))
    library.report()


if __name__ == "__main__":
    main()
