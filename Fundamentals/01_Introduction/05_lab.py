
# #! List (
# append()	
# extend() 
# insert()	
# remove()
# pop()	
# clear()	
# index())

# #* Listeler farklı değişken ve değerleri içerisinde barındıran yapılardır. Listelerde sıralama 0. indexten başlayarak devam eder ve depolama konusunda ram'i kullanır bu yüzden geçici bellekte tutar.
# # list = ["furkan" , 2000 , "kayseri" , True , 26.05]
# # print(list[0])
# # print(list[3])
# # print(list[-1])

# my_family = ["M. YAMAN", "H. YAMAN"]
# print(f"Bir zamanlar sadece {my_family} vardı")

# # region Add New Item
# # Listenin sonuna "A. YAMAN" , "A. E. YAMAN", "Furkan YAMAN" isimlerini ekleyelim
# child = []
# child.append("A. YAMAN")
# child.append("A. E. YAMAN")
# child.append("Furkan YAMAN")
# print(f"Daha sonra aileye sırasıyla üç kişi eklendi : {child}")

# # region Merge Two List
# my_family.extend(child)
# print(f"Ve aile genişledi... {my_family}")

# # region Insert Item Add
# my_family.insert(3,"P. YAMAN")
# my_family.insert(5,"S. YAMAN")
# my_family.insert(7,"M. YAMAN")
# print(my_family)

# # region Update Item 

# my_family[7] = "M. Y. YAMAN"

# print(f"Ve çocuklar evlendi... {my_family}")

# # region Kullanıcıdan alınan girdiye göre eleman ekleme

# a_p = [" YAMAN", "P YAMAN"]
# a_s = ["A. E. YAMAN", "S. YAMAN"]
# f_m = ["Furkan YAMAN", "M. YAMAN"]

# for i in range (1,5):
#     child_name = input("Ve torunlar meydana geldi :").lower()
#     child_order = int(input("Kimin Çocuğu ? : \n 1 A - P \n 2 A E - S \n 3 Furkan - M \n :"))
#     match child_order:
#         case 1:
#             a_p.append(child_name)
#             print(a_p)
#         case 2:
#             a_s.append(child_name)
#             print(a_s)
#         case 3:
#             f_m.append(child_name)
#             print(f_m)

# my_family_1.extend(a_p)
# my_family_1.extend(a_s)
# my_family_1.extend(f_m)

# # region Remove Item
# print(my_family_1)
# my_family_1.pop(len(my_family_1)- 1)
# print(f"Olamaz kedi kumsal Komşuya kaçtı{my_family_1}")
# my_family_1.remove("Furkan YAMAN")
# print(f"Babası peşinden koştu {my_family_1}")

# # endregion

# region


# for person in my_family:
#     print(person)

# for i in range(len(my_family)):
#     print(f" {i}. indexteki birey : {my_family[i]}")

# for ch in "YAMAN":
#     print(ch, end="-")

# for i in range(len("YAMAN")):
#     print(f" \n {i}")

# endregion

#! users = ["Burak Yılmaz" , "Rana Nur Ceylan", "İpek Yılmaz", "Kerim Abdurrahman Burak Yılmaz"]
#* users listesindeki kullanıcılara kurumsal mail adresi craft ediyoruz
#* sample mail adress: rana.ceylan@outlook.com
# todo : Craft edilen mail adresleri mail_adress listesine eklenerek ekrana basılacak.
#? Hint : split(), bir listenin uzunluğu ne olursa olsun son elemanı get etme

# users = ["Burak Yılmaz" , "Rana Nur Ceylan", "İpek Yılmaz", "Kerim Abdurrahman Burak Yılmaz"]
# mail_adresses = []
# domain_name = "@outlook.com"
# for user in users:
#     user_names = user.lower().split(" ")
#     mail_adress = f'{user_names[0]}.{user_names[-1]}{domain_name}'
#     mail_adresses.append(mail_adress)

# print(mail_adresses)

#todo : end-user'dan bir söz öbeği alalım
#? sample --> buRaIk _Ayi?lm2aZu
#* sesli harfleri --> sesli_harfler = []
#* sessiz harfleri --> sessiz_harfler = []
#* yazım hatalarını --> typo_characters = []
#* space karakteri ignore edilecek
#* ilgili listelerdeki hiçbir eleman tekrar etmeyecek
#? Hint : .isdigit .isalpha

# sesli_harfler = []
# sessiz_harfler = []
# typo_characters = []

# words = input("Enter something :")
# for ch in words.lower():
#     if ch.isalpha():
#         if ch not in sesli_harfler and ch not in sessiz_harfler:
#             if ch in "aeıioöuü":
#                 sesli_harfler.append(ch)
#             else:
#                 sessiz_harfler.append(ch)
#     else:
#         if ch == " ":
#             continue
#         typo_characters.append(ch)

# print(f" Yazıdaki yazım hataları :{typo_characters}")
# print(f" Yazıdaki sesli harfler :{sesli_harfler}")
# print(f" Yazıdaki sessiz harfler :{sessiz_harfler}")
    
# Todo : lst_1 ve lst_2 içerisine rastgele 10 sayı üretip dolduralım
#* doldurma işlemini index mantığına göre yapalım
#* örneğin lst_1[0] + lst_2[0] topalanarak lst_3'ün ilgili indexine yazalım
# lst_1 =[]
# lst_2 =[]
# lst_3 =[]

# from random import randint
# for i in range(10):
#     lst_1.insert(i,randint(a=1,b=100))
#     lst_2.insert(i,randint(a=1,b=100))
    
#     lst_3.insert(i, lst_1[i] + lst_2[i])
# print(lst_3)

#! Nested List

# lst_0 = [
#     ["Sarıyer"],
#     ["Etiler", "Nispetiye", "Ulus"],
#     ["Suadiye", ["Feneryolu", "Erenköy"]],
#     [["Beşiktaş", "Maçka"], "Harbiye", ["Nişantaşı"]]
#     ]

# # Ulus
# print(lst_0[1][2])
# # Sarıyer
# print(lst_0[0][0])
# # Erenköy
# print(lst_0[2][1][1])
# # Harbiye
# print(lst_0[3][1])
# # Beşiktaş
# print(lst_0[3][0][0])

#! Slicing (Dilimleme) " : "

# number_list = []

# for i in range(31):
#     if i not in number_list:
#         number_list.insert(i,i)
        
# print(number_list)

#* number_list = [0, 1, 2, 3, 4, 5,
#* 6, 7, 8, 9, 10, 11, 12, 13, 14, 15,
#* 16, 17, 18, 19, 20, 21, 22, 23, 24,
#* 25, 26, 27, 28, 29, 30]

# print(number_list[3:10])
# #? İlk sayı dahil son sayı dahil değil. İki index arasındakileri ayır

# print(number_list[:10])
# #? Başlangıçtan ititbaren ilk 10 index

# print(number_list[21:])
# #? 21 dahil sonraki indexler

# print(number_list[1::3])
# #? 1. indexten başlayarak 3'er artışla liste sonuna kadar

# print(number_list[::5])
# #? Liste başından itibaren beşer beşer artarak

# print(number_list[::-1])
# #? Listeyi tersten yazdırmak

# print(number_list[::-5])
# #? Listeyi sondan başlayarak 5'erli eksiltmek

# print(number_list[20::-5])
# #? Listeyi 20'den başlatarak 5'erli eksiltme

# print(number_list[20:10:-5])
# #? Listeyi 20'den başlayark 10(dahil değil)'a kadar 5'erli eksiltme

# print(number_list[10::-2])
# #* 10'dan geriye ikişerli saydırma

# print(number_list[10:0:-1])
# #* 10'dan geriye 1'e kadar (Geriye doğru saymalarda [a:b:c] a başlangıç noktası b bitiş noktası haline gelir)

#! Unpacking - Unboxing
# my_family_list = [
#     ["M. YAMAN", 59 , "Emekli"],
#     ["H. YAMAN", 53 , "Ev Hanımı"],
#     ["A. YAMAN" , 36 , "Öğretmen"],
#     ["A. E. YAMAN" , 32 , "Doktor"],
#     ["Furkan YAMAN" , 25 , "Avukat - Yazılımcı"]
# ]

# for full_name,age,statue in my_family_list:
#     print(
#         f"Full Name : {full_name}\n"
#         f"Age : {age}\n"
#         f"Statue : {statue}"

#     )


# users = [
#     ['beast', '123'],
#     ['bear', '987'],
#     ['keko', '567']
# ]

# products = [
#     ["Laptop", 850],
#     ["Smartphone", 499],
#     ["Headphones", 79],
#     ["Keyboard", 45],
#     ["Monitor", 220],
#     ["Mouse", 25],
#     ["Smartwatch", 150],
#     ["Tablet", 310],
#     ["External Hard Drive", 95],
#     ["Webcam", 60],
#     ["Laptop", 856]
# ]

# # kullanıcı login olacak
# # register olsun (opsiyonel olarak kullanıcı adı uniq olsun)
# # bütün ürünlerin toplam fiyatı nedir
# # ürün adı Laptop olan ürünlerin fiyatlarını toplayalım
# # kullanıcı ürün search
# # fiyatı 200 TL altında olan ürünler listesinin


# is_system = True

# while is_system:
#     first_process = input(" Sign In ---> 1 \n Sign Up ---> 2 \n Exit : Q \n Select: ")
#     match first_process:
#         case "1":
#             user_name = input("Enter your user name: ")
#             password = input("Enter your password: ")

#             for user in users:
#                  is_signin = True
#                  if user[0] == user_name and user[1] == password:
#                       is_signin = True
#             if is_signin:
#                 print("You have successfully logged into the system.")
#                 second_process = input("Please select the action you would like to perform.\n Total price of all products -> 1\n Product search -> 2 \n Search for products by price range -> 3 \n Exit -> Q")
#                 match second_process:
#                     case "1":
#                         total = 0
#                         for product in products:
#                                 total += product[1]

#                         print(f"Total price : {total}")
#                         is_signin = True
                                
#                     case "2":
#                         search = input("Please enter product name : ")
#                         for product in products:
#                              if product[0] == search:
#                                   print(f"{product[0]}'s price {product[1]}")
#                              else:
#                                 print("Product is not found")
#                     case "3":
#                         max_value = int(input("Enter the max price : "))
#                         min_price = int(input("Enter the min price : "))

#                         for product in products:
#                              if product[1] < max_value and product[1] > min_price:
#                                   print(f"{product[0]}'s price {product[1]}")

#                     case "Q":
#                         print("Exit to system. Please wait...")
#                         is_system = False
#                         break
#             else:
#                 print("username or password is incorrect. Log in to the system again to create an account.")
#                 break
            
#         case "2":
#             user_name = input("Enter your user name: ")
#             password = input("Enter your password: ")

#             is_exist = False
#             for user in users:
#                 if user[0] == user_name:
#                     is_exist = True
                    
#             if is_exist:
#                     print(f"{user_name} : This username already exists")
#             else:
#                     new_users = [user_name,password]
#                     users.append(new_users)

#                     print(f"Mr/Mrs {user_name}\n Your username has been added to the system! Registration successful.")
#                     print(users)



#         case "Q":
#             print("Uygulamadan çıkılıyor...!")
#             is_system = False
#             break

#         case _:
#             print("Lütfen uygun değeri giriniz")

# for index,item in enumerate(my_family):
#     print(f"Index : {index}")
#     print(f"Person : {item}")

# todo : rastegele üretilmiş 10 sayı ile liste oluştur. (List comprehensions)



# lst = [randint(0,100) for _ in range(10)]
# print(lst)

# todo : rakamların karesini alıp listeye ekleyelim

# lst = [i**2 for i in range(10)]
# print(lst)

# todo : 0 ile 100 arasındaki çift sayıları listeye ekleyelim

# lst = [i for i in range(101) if i % 2 == 0]
# print(lst)


# fruits = [
#     "Apple", "Banana", "Orange", "Strawberry", "Grape",
#     "Pineapple", "Mango", "Blueberry", "Watermelon", "Peach",
#     "Cherry", "Pear", "Plum", "Raspberry", "Kiwi",
#     "Lemon", "Lime", "Avocado", "Pomegranate", "Coconut"
# ]

# todo : İçinde a geçen meyveleri listeye ekle

# print([fruit for fruit in fruits if "a" in fruit.lower()])

# todo : İçinde "an" geçen meyveler için True geçmeyenler için False listeye ekle

# print([True if "an" in fruit.lower() else False for fruit in fruits])

# todo : ÇArpım tablosu oluşturalım

# for i in range(1,11):
#     for j in range(1,11):
#         print(f"{i} x {j} = {i*j}")
#     print("-------------")

#* List comprehension ile yapalım
# print([[f"{i} x {j} = {i*j}" for i in range(1,11)] for j in range(1,11)])



