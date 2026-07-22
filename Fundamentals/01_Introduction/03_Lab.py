
#! Loops
#? While - For tekrarlı olarak yaptırmak istediğimiz işler için kullanırız.

# counter = 0
# while counter <= 9:
#     print(counter)
#     counter = counter + 1 # counter += 1

#todo : 0 - 100 arasındaki sayıları ekrana yazdırın

# counter = 0
# while counter <= 100:
#     print(counter, end = "-")
#     counter = counter + 1

#todo : 100 - 0 arasındaki sayıları geriye doğru ekrana yazdırın

# counter = 100
# while counter >= 0:
#     print(counter, end = " | ")
#     counter = counter - 1

#todo 0 - 100 arasında kaç tane çift kaç tane tek sayı var saptayalım ve ekrana yazdıralım

# counter = 100
# while counter >= 0:
#     counter = counter - 1
#     if counter %2 == 0:
#         print(f" 0 ile 100 arasındaki çift sayılar : {counter}")
#     elif counter %2 == 1:
#         print(f" 0 ile 100 arasındaki tek sayılar : {counter}")

# counter = 0
# even = 0
# odd = 0

# while counter <= 100:
#     if counter % 2 == 0:
#         even += 1
#     else:
#         odd += 1
#     counter += 1

# print(f"Even Count: {even} \nOdd Count: {odd}")

#todo 0 - 100 arasındaki çift ve tek sayıların toplamlarını bulup ekrana yazdıralım.

# counter = 0
# even = 0
# odd = 0

# while counter <= 100:
#     if counter % 2 == 0:
#         even = even + counter

#     else:
#         odd = odd + counter
    
#     counter = counter + 1

# print(f" Total Even {even} \n Total Odd {odd}")

#todo : Mini bir hesap makinesi yapalım
#* Kullanıcı istediği kadar işlem yapabilecek. Hint --> infinitive loop
#* Sadece 2 tam sayı üzerinden işlem yapılacak
#? 4 işlem içerecek
#* İşlem türüne göre gerekli olrak "e" girerse uygulama durulacak
#* Try except kalıpları yer alacak
#* match case 
#? Login sistemi olacak , kullanıcının 3 hakkı olacak

# enter = 3
# choise = True

# while enter >= 0:
#     user_name = input("Please enter username : ").lower()
#     password = int(input("Enter four-number password : "))
#     if user_name == "yaman" and password == 2605:
#         print("Welcome to system...!")

#         while choise:
#             answer_1 = input("Would you like to access the calculator? Yes | No ").lower()
#             try:
#                 if answer_1 == "yes":

#                     match_symbol = input("Select the symbol of the mathematical operation you want to perform (+ | - | / | x ): ")
                    
#                     number_1 = int(input("Enter number 1 : "))
#                     number_2 = int(input("Enter number 2 : "))
                    
#                     match match_symbol:

#                         case "+":

#                             result = number_1 + number_2
#                             print(f" {number_1} + {number_2} = {result}")

#                         case "-":

#                             result = number_1 - number_2
#                             print(f" {number_1} - {number_2} = {result}")

#                         case "/":

#                             result = number_1 / number_2
#                             print(f" {number_1} / {number_2} = {result}")

#                         case "x":

#                             result = number_1 * number_2
#                             print(f" {number_1} * {number_2} = {result}")
                            
#                         case _:
#                             print("Invalid value..!")

#                 elif answer_1 == "no":
#                     print("Exit the system, please wait")
#                     choise = False

#             except (ZeroDivisionError, ValueError, TypeError) as err:
#                 print(f' Error : {err}')
    
#     else:
#         print("Invalid account...")
#         enter = enter - 1

# else: # While komutuna da else çıkabiliriz !
#     print("Your account suspended !")

#todo : While loop kullanılarak faktöriyel hesaplayın !

# number = int(input("enter number : "))
# faktoriel = number

# if faktoriel <0:
#     print("Negative numbers has nat faktoriel")
# elif faktoriel == 0 or faktoriel == 1:
#     print(f" {number}! : 1")
# else:
#     result = 1

#     while faktoriel > 0:
#         result *= faktoriel
#         faktoriel -= 1
    
#     print(f"{number}! = {result}")

#todo : Kullanıcıdan bir sayı alarak asal olup olmadığını kontrol edip ekrana yazdıralım:

# number = int(input("Please enter a number : "))

# if number < 2:
#     print("It is not possible to check whether numbers less than 2 are prime or not.")
# else:
#     is_prime = True

#     counter = 2
#     while counter < number:
#         if number % counter == 0:
#             is_prime = False
#             break
#         counter += 1

#     if is_prime: # is_prime is True:
#         print(f" {number} is prime..!")
#     else:
#         print(f"{number} is not prime..!")