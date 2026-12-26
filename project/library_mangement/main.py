from project.library_mangement.book import book
from project.library_mangement.student import student
from project.library_mangement.library import library

library=library()
book1 = book(745,'ramwalk','AARAV',24)
book2 = book(253,'arv','aarav',89)

student1 = student(74503,'AARAV','IT',2)
student2 = student(25304,'arv','CSE',3)

library.add_book(book1)
library.add_book(book2)
library.add_student(student1)
library.add_student(student2)
print("\n-----ALL BOOKS------")
library.display_book()
print("\n-----search book ------")
library.search_book("ramwalk")