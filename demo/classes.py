# using dynamic concept of classes, identify atleast 7 classes with atleast 7 attributes and create atleast 7 objects
# Creating class Phone
class Phone:
    def __init__(self, brand, model, os, ram, storage, camera, price):
        self.brand = brand
        self.model = model
        self.os = os
        self.ram = ram
        self.storage = storage
        self.camera = camera
        self.price = price

# object of class Phone(phone1)
phone1 = Phone("OPPO", "A5 2020", "Android", "3GB", "64GB", "108MP", 500000)

# Creating class House
class House:
    def __init__(self, location, size, bedrooms, bathrooms, price, color, owner):
        self.location = location
        self.size = size
        self.bedrooms = bedrooms
        self.bathrooms = bathrooms
        self.price = price
        self.color = color
        self.owner = owner

# object of class House(house1)
house1 = House("Lira", "200sqm", 3, 2, 300000, "Maroon", "Mrs. Margret")

# Creating class Employee
class Employee:
    def __init__(self, kname, kemp_id, kdepartment, kposition, ksalary, kage, kexperience):
        self.name = kname
        self.emp_id = kemp_id
        self.department = kdepartment
        self.position = kposition
        self.salary = ksalary
        self.age = kage
        self.experience = kexperience

# object of class Employee(employee1)
employee1 = Employee("Mercy", "E0771", "IT", "Software Developer", 10000000, 20, 5)

# Creating class Book 
class Book:
    def __init__(self, title, author, isbn, genre, pages, publisher, price):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.pages = pages
        self.publisher = publisher
        self.price = price

# object of class Book(book1)
book1 = Book("Things Fall Apart", "Chinua Achebe", "978-0385474542", "Historical Fiction", 209, "Heinemann", 25000)

# Creating class Student
class Student:
    def __init__(self, name, age, gender, student_id, course, year, color):
        self.name = name
        self.age = age
        self.gender = gender
        self.student_id = student_id
        self.course = course
        self.year = year
        self.color = color
# object of class Student
student1 = Student("Marklyn", 20, "Female", "S101", "Software Engineering", 2025, "chocolate")

# creating class Movie
class Movie:
    def __init__(self, title, director, genre, year, duration, rating, language):
        self.title = title
        self.director = director
        self.genre = genre
        self.year = year
        self.duration = duration
        self.rating = rating
        self.language = language
# object of class Movie
movie1 = Movie("All American", "Rob Hardy", "Sports drama", 2018, "6 seasons", 7.7, "English")


class Hospital:
    def __init__(self, name, location, capacity, type, established, rating, owner):
        self.name = name
        self.location = location
        self.capacity = capacity
        self.type = type
        self.established = established
        self.rating = rating
        self.owner = owner
# object of class Hospital
hospital1 = Hospital("Mulago Hospital", "Kampala", 1500, "Public", 1962, 4.5, "Government")