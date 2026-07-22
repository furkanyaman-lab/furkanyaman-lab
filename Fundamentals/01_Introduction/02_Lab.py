
#! Karar Mekanizmalaru (if - else , Match - Case)

# x = int(input("Please entry X :"))
# y = int(input("Please entry Y :"))

# if x > y:
#     print(f'{x} is greater than {y}')
# elif x == y:
#     print(f'X equals Y')
# else:
#     print(f'{y} is greater than {x}')

# #todo: Kullanıcıdan bir tane tam sayı alalım. Bu sayı pozitif mi, negatif mi, sıfır mı bulalım. Ekrana yansıtalım.
# number = int(input("Please entry a number: "))
# if number>0:
#     print(f'{number} is positive')
# elif number<0:
#     print(f'{number} is negative')
# else:
#     print(f'{number} is equal 0')

#todo: Kullanıcıdan bir tane tam sayı alalım. Bu sayı çift mi, tek mi ekrana yazdıralım!

# number = int(input("Please entry a number: "))

# if number %2 == 0:
#     print(f'{number} is even')
# else:
#     print(f'{number} is odd')

# number = int(input("Please entry a number: ")) #! az kod yazmak clean kod yazmak değildir. Okunabilir kod kod bloğunun doğru ve anlaşılır parçalara ayrılamsından oluşur.

# result = number % 2

# if result == 0:
#     print(f'{number} is even')
# else:
#     print(f'{number} is odd')

#todo: Kullanıcıdan mevsim bilgisi alınmasının ardından girdiye göre ayların ekrana yazdırılması.

# print("""
#     1-Winter
#     2-Spring
#     3-Summer
#     4-Autumn
# """)

# choise = int(input("Please entry number of season: "))

# if choise == 1:
#     print(f'Your choise is {choise}, Winter consists of the months of December, January and February')
# elif choise == 2:
#     print(f'Your choise is {choise}, Spring consists of the months of March, April and May')
# elif choise == 3:
#     print(f'Your choise is {choise}, Summer consists of the months of June, July an August')
# elif choise == 4:
#     print(f'Your choise is {choise}, Autumn consists of the months of September, October and November')
# else:
#     print("Please enter a valid number !")

#! lower fonksiyonu sayesinde girilen değerin büyük/ küçük harf farketmeksizin koşullara eşitliği sağlanabilir. Input fonksiyonu default olrak string şeklinde çalışır.
# season = input('Type a season : ').lower()

# if season == 'winter':
#     print("December, January and February")
# elif season == 'spring':
#     print("March, April and May")
# elif season == 'summer':
#     print("June, July and August")
# elif season == 'autumn':
#     print("September, October and November")
# else:
#     print("There is no such season. Are you allen?")

#todo : Kullanıcıdan alınan 3 sayının en büyüğünü bulan bir kod yazalım. (a>b , a>c ise a en büyüktür)

# a = int(input("(A) Please entry a number: "))
# b = int(input("(B) Please entry a number: "))
# c = int(input("(C) Please entry a number: "))

# if a > b and a > c:
#     print(f'{a} - A is gratest number')
# elif b > a and b > c:
#     print(f'{b} - B is gratest number')
# elif c > a and c > b:
#     print(f'{c} - C is greatest number')
# else:
#     print("The numbers you enter may be equal")

#todo : Kullanıcıdan bir adet ürün ismi alarak ilgili reyona yönlendirme yapan ekran yazalım.
#* Ürün adı Elma - Armut - Domates ise sebze/meyve reyonuna yönlendir.
#* Ürün adı Kalem - Defter - Silgi ise kırtasiye reyonuna yönlendir.
#* Ürün adı Çikolata - Gofret - Bisküvi ise atıştırmalık reyonuna yönlendir.

# product = input("Please entry your product: ").lower()

# if product == 'apple' or product == 'pineaple' or product == 'tomato':
#     print(f'{product} is a fruit or vegatable. You can go to the grocery section ')
# elif product == 'pen' or product == 'notebook' or product == 'eraser':
#     print(f'{product} is a stationery. You can go to the stationery section ')
# elif product == 'chocolatte' or product == 'wafer' or product == 'cookie':
#     print(f'{product} is a snack. You can go to the snack section ')
# else:
#     print(f'{product} is out of stock. Please entry a valid product!')

#todo : Kullanıcıdan kullanıcı adı ve şifre alan ve onun sistemdeki veri ile eşleşmesi halinde karşılama mesajı gönderen eşleşmemesi durumunda ise hata mesajı veren bir kod yazalım.

# user_name = input("Please entry your user name :")
# password = input("Please enter your four-digit password : ")

# if user_name == 'yaman' and password == '2605' :
#     print(f'Mr {user_name}, welcome !')
# else:
#     print("You are not registered. Please contact the administrator.")

#! Nested if (iç içe koşul bağlantıları)

#todo : Kullanıcı için giriş sistemi oluştur ve sonrasında kilo ve boy bilgisi alarak bmi hesaplayarak çıktı ver.

#? Alternatif kullanım !!!

# user_name = input("Please enter your user name: ")
# password = input("Please enter your four-digit password: ")

# if user_name == "yaman" and password == "2605":
#     print(f'{user_name}, welcome...')
#     weight = float(input("Please enter your weight: "))
#     height = float(input("Please enter your height: "))
#     bmi = weight / (height * height)
#     if 0<= bmi < 18.5:
#         status = 'Underweight'
#         advice = 'You should gain weight'
#     elif 18.5 <= bmi < 25:
#         status = 'Normal'
#         advice = 'You are in an ideal situation'
#     elif 25 <= bmi < 30:
#         status = 'Overweight'
#         advice = 'You should lose weight'
#     elif 30 <= bmi < 35:
#         status = 'Obese'
#         advice = 'You need to lose weight urgently'
#     elif 35 <= bmi:
#         status = 'Extremely obese'
#         advice = 'See your doctor as soon as possible'
#     else:
#         print("Your BMI is unvalid")
#         exit()

#     print(f'Username : {user_name}\n'
#         f'Your BMI : {bmi}\n'
#         f'Status : {status}\n'
#         f'Assessment : {advice}')
    
# else:
#     print("Unvalid account!")

#todo : Bir kitap 5 $
#* kullanıcıdan satın aldığı kitap sayısını alalım 
#* Alınan kitap sayısı 1 ile 5 arasında ise %5 iskonto
#* Alınan kitap sayısı 6 ile 10 arasında ise %10 iskonto
#* Alınan kitap sayısı 11 ile 15 arasında ise %15 iskonto
#* Alınan kitap sayısı 16 ile 20 arasında ise %20 iskonto
#* Toplam fiyata alınan kitap sayısına göre indirim uygulanrak ödenecek toplam tutar ekrana yazdırılsın

# book_pieces = int(input("Welcome, please enter your books pieces : "))
# payment = 5 * book_pieces

# if 1 <= book_pieces <= 5:
#     account =  (payment) - payment * 5/100        #* yüzdelik indirimi hesaplarken payment * 0.95 ve devamı değerler de kullanılabilir.
# elif 6 <= book_pieces <= 10:
#     account = (payment) - payment * 10/100
# elif 11 <= book_pieces <= 15:
#     account = (payment) - payment * 15/100
# elif 16 <= book_pieces :
#     account = (payment) - payment * 20/100
# else:
#     print("Please enter a valid unit ")
#     exit()

# print(f'Amount you have to pay {account} $')

#todo : kullanıcıdan araç türü ve ve hız bilgisi alalım
#* araç türü otomobil ve hız 60'tan büyükse cezalı değilse ceza yok
#* araç türü kamyon ve hız 40'tan büyükse cezalı değilse ceza yok
#* araç türü motorsiklet ve hız 70'tan büyükse cezalı değilse ceza yok

# vehicle = input('Please enter your vehicle type : ').lower()
# speed = int(input('Please enter your speed : '))

# if speed > 0 and (vehicle =='car' or vehicle =='truck' or vehicle =='motorbike'):
#     if vehicle == 'car' and speed > 60:
#         print(f'{speed} : Your speed is high')
#     elif vehicle == 'truck' and speed > 40:
#         print(f'{speed} : Your speed is high')
#     elif vehicle == 'motorbike' and speed > 70:
#         print(f'{speed} : Your speed is high')
#     else:
#         print(f'{speed} : Your speed is normal')
# else:
#     print(f'The data you entered is not valid')

#! Match case yapıları

#todo: Kullanıcıdan mevsim bilgisi alınmasının ardından girdiye göre ayların ekrana yazdırılması.

# season = input('Type a season : ').lower()

# match season:
#     case 'winter':
#         print("December, January and February")
#     case 'spring':
#         print("March, April and May")
#     case 'summer':
#         print("June, July and August")
#     case 'autumn' |  'fall':  #Match case yapılarında | ifadesi or kullanımının karşılığıdır.
#         print("September, October and November")
#     case _:
#         print("There is no such season. Are you allen?")

#! match - case yapıları, durum (station) kontrolü için sıklıkla tercih edilir.

# netflix_account_status = 'active'

# match netflix_account_status:
#     case 'active':
#         pass
#     case 'passive':
#         pass
#     case 'unpaid invoice':
#         pass
#     case _:
#         print('None')

#! Match - case içerisinde 'and' kullanımı:
# todo kitap sayısı - iskonto uygulaması örneği

# book_pieces = int(input("Welcome, please enter your books pieces : "))
# payment = 5 * book_pieces

# match book_pieces:
#     case pieces if 1 <= book_pieces <= 5:
#         account =  (payment) - payment * 5/100        #* yüzdelik indirimi hesaplarken payment * 0.95 ve devamı değerler de kullanılabilir.
#     case pieces if 6 <= book_pieces <= 10:
#         account = (payment) - payment * 10/100
#     case pieces if 11 <= book_pieces <= 15:
#         account = (payment) - payment * 15/100
#     case pieces if 16 <= book_pieces :
#         account = (payment) - payment * 20/100
#     case _:
#         print("Please enter a valid unit ")
#         exit()

# print(f'Amount you have to pay {account} $')

#! ternery if - tek satırlık if else kullanımı
# todo yaş bilgisine göre kullanıcıya durum bildiiren uygulama

# age = int(input('Please enter your age: '))
# status = 'adult' if age >= 18 else 'child'

# print(status)

# todo Kullanıcıdan alınan sayının pozitif veya negatif olduğunu çıktılayan uygulama

# number = int(input('Please enter a number : '))

# print(f"Status : {'positive' if number >0 else 'negative'}")

#! nested ternery if
# todo KUllanıcıdan alınan not bilgisine göre harf notunu açıklayan uygulama

# exam_score = int(input('Please enter your exam score : '))
# # result = 'AA' if exam_score >= 80 else 'BB' if exam_score >= 60 else 'CC'
# # print(f'Result: {result}')

#*** ternery if'İn açık hali *******

# if exam_score >= 80:
#     print('AA')
# else:
#     if exam_score >=60:
#         print('BB')
#     else:
#         print('CC')

#! Try - Except - Finally
#* Son kullanıcı tarafından beklenen istisnai durumlarda kod sisteminin hataya düşmemesi ve kod devamlılığı için başvurulan yöntemdir.
# todo Kullanıcıdan alınan sayılarla bölme işlemi yapan uygulama geliştirelim
#! Dikkat : Bir sayı sıfıra bölünemez. Bu durumda aritmetik işlemler fonksiyonu hata verir

# try:
#     divided = int(input('Please Enter the number to divide : '))
#     dividing = int(input('Please Enter the divisor number : '))
#     calculation = divided / dividing
#     print(f' Result : {calculation}')
# except ZeroDivisionError as error: #! Exception bütün hata kodlarının içeren class'tır. Kullanılması oldukça maliyetli olduğundan son çare olarak denenebilir.
#     print(' Error : "0" cannot be used as a divisor')
#     #! hata alınması durumunda kendinize mail gönderilmesini sağlayabilirisiniz. Bu durum pratik faydalar içerir.
#     #* log --> uygulamada ne oldu ne bitti bunların kayıtlarının tutulamsına "log" denir.
#     print(f'{error}')
# except ValueError as value_error:
#     print('Error : Please enter only a numbers')
# finally:
#     print('Thanks for using our app')

# todo Akıllı Bütçe Planlama Asistanı | Aylık gelir-gider takibi yapan ve tasarruf önerileri sunan program.
#? Özellikler:
#* Kullanıcıdan aylık gelir al (try-except ile kontrol)
#* Gider kategorileri sor: Kira, Fatura, Yemek, Eğlence, Ulaşım
#*Her kategori için harcama miktarı al
#*nested if ile harcama analizi:

#* Kira gelirin %40'ından fazla VE tasarruf yok → Uyarı
#* Eğlence gelirin %20'sinden fazla VEYA tasarruf %10'dan az → Öneri


#* match-case ile finansal durum kategorisi belirle:

#* Tasarruf > %20 → Mükemmel
#* Tasarruf %10-20 → İyi
#* Tasarruf %0-10 → Dikkat
#* Eksi tasarruf → Tehlike


#* ternary if ile acil durum fonu yeterlilik kontrolü
#* f-string ile detaylı rapor ve grafik gösterimi (ASCII art)
#* try-finally ile program sonunda özet kaydet

# salary = int(input("Please enter your salary : "))
# is_play = True
# while is_play:
#     expenses = input("Please enter the expense type number : \n 1- Rent \n 2- Bills \n 3- Foods \n 4- Entertainment \n 5- Transportation \n 6- Other \n 8-Exit \n Your choise : ").lower()
#     if expenses == '8' or expenses == 'exit':
#             print('Goodbye')
#             is_play = False
#     else:
#         match expenses:
#             case "1" | 'rent':
#                 rent = int(input("Please enter your rent : "))
#                 rent_percent = (rent/salary) * 100
#                 if rent_percent < 30:
#                     print(f" Your raito is {rent_percent} : ideal ratio")
#                 else:
#                     print(f" Your raito is {rent_percent} : high ratio")

#             case "2" | 'bills' :
#                 bills = int(input("Please enter yours bills : "))
#                 bills_percent = (bills/salary) * 100
#                 if 5 < bills_percent <= 10:
#                     print(f"Your ratio is {bills_percent} : ideal ratio")
#                 elif bills_percent > 10:
#                     print(f" Your raito is {bills_percent} : high ratio")
#                 elif bills_percent < 5:
#                     print(f" Your raito is {bills_percent} : excellent")

#             case "3" | 'foods':
#                 foods = int(input("Please enter yours foods pay : "))
#                 foods_percent = (foods/salary) * 100
#                 if 10 <= foods_percent < 15:
#                     print(f"Your ratio is {foods_percent} : ideal ratio")
#                 elif foods_percent > 15:
#                     print(f" Your raito is {foods_percent} : high ratio")
#                 elif foods_percent < 10:
#                     print(f" Your raito is {foods_percent} : excellent")

#             case "4" | 'entertainment':
#                 entertainment = int(input("Please enter your entertainment pays : "))
#                 entertainment_percent = (entertainment/salary) * 100
#                 if 5 < entertainment_percent <= 10:
#                     print(f"Your ration is {entertainment_percent} : ideal ratio")
#                 elif entertainment_percent > 10:
#                     print(f" Your raito is {entertainment_percent} : high ratio")
#                 elif entertainment_percent < 5:
#                     print(f" Your raito is {entertainment_percent} : I think you need to have some fun ")

#             case "5" | 'transportation':
#                 transportation = int(input("Please enter yours transportation pay : "))
#                 transportation_percent = (transportation/salary) * 100
#                 if 10 <= transportation_percent < 15:
#                     print(f"Your ratio is {transportation_percent} : ideal ratio")
#                 elif transportation_percent >= 15:
#                     print(f"Your ratio is {transportation_percent} : high ratio")
#                 elif transportation_percent < 10:
#                     print(f"Your ratio is {transportation_percent} : excellent")

#             case "6" | 'other':
#                 other = int(input("Please enter yours other pays : "))
#                 other_percent = (other/salary) * 100
#                 if 5 < other_percent <= 10:
#                     print(f"Your ratio is {other_percent} : ideal ratio")
#                 elif other_percent > 10:
#                     print(f"Your ratio is {other_percent} : high ratio")
#                 elif other_percent <= 5:
#                     print(f"Your ratio is {other_percent} : excellent")
#                 break

#             case _:
#                 print('Please enter valid type !')

# total_percent = rent_percent + bills_percent + foods_percent + entertainment_percent + transportation_percent + other_percent
# print(f"Your total expenses {total_percent} Tasarrufunuz : {'excellent' if 100 - total_percent>0 else 'you need more money'}")
#todo : Hesaplama otomasyonu : 
# #* Aritmetik işlemlerin bir menüde sunulduğu ve seçime göre işlem için veri alınarak sonucun kullanıcıya verildiği uygulama yaz.

# welcome = """
# (1) Plus
# (2) Minus
# (3) Division
# (4) Multiply
# (5) Exit
# """

# key = 1

# while key == 1:
#     print(welcome)
#     example = input("please select math operation number : ")

#     if example == "1":
#         number_plus = int(input("Enter number 1 : "))
#         number_plus_2 = int(input("Enter number 2 : "))
#         print(f" Result : {number_plus + number_plus_2}")

#     elif example ==  "2":
#         number_minus = int(input("Enter minuend number : "))
#         number_minus_2 = int(input("Enter subtrahend number : "))
#         print(f" Result : {number_minus - number_minus_2}")

#     elif example == "3":
#         number_dividend = int(input("Enter dividend number : "))
#         number_divisor = int(input("Enter divisor number : "))
#         print(f" Result : {number_dividend / number_divisor}")

#     elif example == "4":
#         number_faktor = int(input("Enter number 1 : "))
#         number_faktor_2 = int(input("Enter number 2 : "))
#         print(f" Result : {number_faktor * number_faktor_2}")

#     elif example == "5":
#         print("Good bye")
#         key = 0
        
#     else:
#         print(" Error unvalid value ")
#         print("Please enter valid value : " , welcome)

#! Bazı durumlarda enduser'da oluşabilecek aksiliklere karşın bilerek Exception kendimiz Raise ederiz

# try:
#     mail_adresse = input("Please enter your mail adresse : ")

#     if '@' not in mail_adresse:
#         raise TypeError("Mail adress have to contains '@' symbol...!")
# except TypeError as err:
#     print(err)