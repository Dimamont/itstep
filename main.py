try:
    with open("text.txt", 'w') as f:
        f.write("Hello")

    file = open("text.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError:
    print("file ne naiden")
else:
    print("file prochitan")
finally:
    print("finish")

# try:
#     print("Start")
#     print(error)
#     print("No errors")
# except:
#     print("There is error")
# print("finish")

# class Person:
#     def __init__(self,name):
#         self.name = name
# person = Person("Sanzhar")
# print(person.name)
# setattr(person, 'name', 'Olzhas')
# print(person.name)




# class Human:
#     def __init__(self,name = "Human"):
#         self.name = name
# class Auto:
#     def __init__(self,brand):
#         self.brand = brand
#         self.passengers = []
#     def add_passengers(self,human):
#         self.passengers.append(human)
#     def print_passengers(self):
#         if self.passengers != []:
#             for passengers in self.passengers:
#                 print(passengers.name)
#         else:
#             print("nikogo net")

# p1 = Human("Sanzhar")
# car = Auto("BMW")
# car.add_passengers(p1)
# car.print_passengers()