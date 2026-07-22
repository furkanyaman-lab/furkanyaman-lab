

#! Variable (Değişken)
#? Değişken tanımlarken dikkat edilecek hususlar
#* 1. Değişken isimleri rakam ile başlamaz
#* 2. Boşluk karakteri içermez, boşluk yerine "_" sembolü kullanılır
#* 3. Türkçe karakter kullanmayalım.
#todo: Not --> Yukarıdaki satırlar yorum satırıdır (Comment Line). Interpeter tarafından yorumlanmazlar yani çalıştırılmazlar.
#! Not: IDE'ler kodları yukarıdan aşağıya doğru satır satır çalıştırırlar.


user_name = 'beast' 
# print(user_name)
# print(type(user_name))

#! Not: Python'da değişkenler içerisine attığımız değerin tipine sahip olurlar.
#todo: Yukarıdaki user_name değişkenin tipi string'tir. 

x = 10 #* x değişkeninin tipi integer'dır.
y = 3.14 #? y değikebinin tipi float'tır.
is_active = True #* True yada False değer alan değişkenler boolean yada  bool olarak isimlendirilir.
# print(x + y)
# print(is_active)

#! Aritmatiksel İşlemler
number_1 = int(input('Type a number: '))
number_2 = int(input('Type a number: '))

result = number_1 + number_2

# print(result)

num_1 = int(input('Type a number: '))
num_2 = int(input('Type a number: '))

result = num_1 - num_2

# print(result)

#! Kullanıcıdan alınan kenar bilgisine göre karenin alanını ve çevresini hesaplayan ve sonuçları çıktı veren uygulamayı geliştirelim.

#* Kendi uygulamam
kenar = int(input('karenin kenar uzunluğunu giriniz: '))

result_alan = kenar *kenar

result_cevre = kenar *4

result_alan_text = "karenin alanı :" 
result_cevre_text = "karenin çevresi :"
# print(result_alan_text, result_alan)
# print(result_cevre_text, result_cevre)

#* Eğitimci uygulaması:
edge = float(input("Edge: "))

area = edge * edge
premiter = edge * 4

# print('Area :' , area)
# print(f'Premiter : { premiter}') #? Diğer bir formatta f string ifadesinin içerisine sistematik olarak diğer değişkenleri yerleştirebiliriz. Bu kullanımı tercih et!!!

# print(f'Area: {area} - Premiter {premiter}') #* Tek çıktı üzerinde birleştirelim !

#! Kullanıcıdan alınan kısa ve uzun kenar bilgilerine göre dikdörtgenin alan ve çevresini hesaplayan ve sonuçları çıktı veren uygulamayı geliştirelim.

edge_short = float(input("Short Edge :"))
edge_long = float(input("Long Edge :"))

area = edge_short * edge_long
premiter = (edge_long + edge_short) * 2

# print(f'Area: {area} - Premiter {premiter}')

#! Kullanıcıdan alınan yükseklik ve taban bilgilerine göre üçgenin alan ve çevresini hesaplayan ve sonuçları çıktı veren uygulamayı geliştirelim.

height = int(input("Height of triangle :"))
base = int(input("Base of triangle :"))

# print(f'Area of triangle : {int((height * base) / 2)}')  #* f fonksiyonu {} içerisine tek satırlık işlemleri kabul eder

# #! Kullanıcıdan alınan yarıçap bilgilerine göre dairenin hacim, alan ve çevresini hesaplayan ve sonuçları çıktı veren uygulamayı geliştirelim.

radius = int(input("Please enter radius information : "))

# print(f"Area of Circle : {radius * radius } π - Premiter of Circle : {2*radius} π - Volume of Sphere {4/3 * radius*radius*radius } π")
