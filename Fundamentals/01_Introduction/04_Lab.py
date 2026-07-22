
#! For loop
#* "in" operatörü - "range()" fonksiyonu

#* in operatörü
# print("b" in "burak")
# print("z" in "burak")

#* not in operatörü
# print("b" not in "burak")
# print("z" not in "burak")

#* range() fonkisyonu
# for i in range(10):
#     print(i)

# for i in range(5, 10):
#     print(i)

# for i in range(10, 20, 2): # ilk sayı başlangıç, ikinci sayı bitiş (dahil değil), üçüncü sayı artış miktarı
#     print(i)

#todo : Kullanıcıdan başlangıç, bitiş ve artış miktarlarını alalım.
#? kullanıcının belirlediği bu şartlara göre oluşan sayıları ekrana yazdıralım.
# for i in range(int(input("Enter the first number : ")), int(input("Enter the last number : ")), int(input("Enter the increase amount : "))):
#     print(i)

#* ya da range fonksiyonuna değişkenler atanabilir.

# first_number = int(input("Enter the first number : "))
# last_number = int(input("Enter the last number : "))
# increase = int(input("Enter the increase amount : "))

# for i in range(first_number, last_number, increase):
#     print(i, end="-")

#todo : 0-100 arasındaki sayıları ekrana yazdıralım.

# for i in range(0,101):
#     print(i)

#todo : 100-0 arasındaki sayıları ekrana yazdıralım.

# for i in range(101,0):
#     print(i)

#todo : 0-100 arasındaki çift ve tek sayıların toplamını ekrana yazdıralım.
# even = 0
# odd = 0
# for i in range(101):
#     if i % 2 ==0:
#         even += i
#     else:
#         odd += i

# print(f"Total Evens : {even} || Total Odd : {odd}")

#* ya da ikişerli artan ardışık sayıların toplamı şeklinde yazabiliriz.

# even = 0
# odd = 0
# for i in range(0,101,2):
#         even += i
# for i in range(1,100,2):
#         odd += i
# print(f"Total Evens : {even} || Total Odd : {odd}")

#* modül ekleme. Randint fonksiyonu rastgele sayı üretmekte kullanılır.
#todo : Rastgele 10 sayı üretilip bunu ekrana yansıt.
from random import randint
# counter = 1
# while counter <= 10:
#     random_number = randint(0,100)
#     print(f"{counter}. üretilen sayı : {random_number}")
#     counter += 1
#* ya da for döngüsü ile
# for i in range(1,11):
#     random_number = randint(a=0, b=100)
#     print(f"{i}. üretilen sayı : {random_number}")

#todo : Rastgele sayıları 3 tahminle bilmeye çalıştırılan uygulama

# random_number = randint(a=1,b=100)
# try_number = 2
# while try_number >= 0:
#     try:
#         number = int(input("write your prediction : "))
#     except (ValueError,NameError):
#         print("please enter only positive number")
        
#     if number==random_number:
#         print("Wonderfull ! Your answer is correct. ")
#         break
#     else:
#         if try_number==0:
#             print("Game Over!")
#             print(f"Number is {random_number}")
#         else:
#             print({f" Wrong ! You have {try_number} attempts"})
#     try_number -= 1

# todo : Sınav Notu ve Harf Hesaplayıcı
# try:
#     question = int(input("How many classes do you have? : "))
#     while question > 0:
#         lesson = input("Enter your lesson : ")
#         exam = int(input(f"Enter your {lesson} exam points : "))
#         if exam <= 100:
#             if exam >= 90:
#                 print(f" {lesson} : AA")
#             elif exam >= 75:
#                 print(f" {lesson} : BB")
#             elif exam >= 60:
#                 print(f" {lesson} : CC")
#             elif exam >= 50:
#                 print(f" {lesson} : DD")
#             elif exam < 50:
#                 print(f" {lesson} : you failed the exam")
#             question -= 1
#         else:
#             print("Your score must be between 0 and 100?")
        

# except (ValueError,NameError):
#     print("Please enter valid value")

#todo : Kullanıcıya rastgele etkinlik öneren uygulama

# activities_number = int(input("How many activity suggestions would you like? \n (Please select a number between 1-10) : "))
# while activities_number > 0:
#     random_number = randint(a=1,b=100)
#     match random_number % 10:
#         case 1:
#             print(f"Swimming")
#         case 2:
#             print(f"Reading a book")
#         case 3:
#             print(f"Cycling")
#         case 4:
#             print(f"Cooking dinner")
#         case 5:
#             print(f"Learning Python")
#         case 6:
#             print(f"Watching a movie")
#         case 7:
#             print(f"Walking the dog")
#         case 8:
#             print(f"Playing chess")
#         case 9:
#             print(f"Listening to music")
#         case 0:
#             print(f"Doing Yoga")
#     activities_number -= 1

        