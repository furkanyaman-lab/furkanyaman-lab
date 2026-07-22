

#! Dictionary (Sözlükler)

# relase_year_movie = {
#     'Fight Club': 1999,
#     'Matrix': 1999,
#     'Interstaller': 2014,
#     'Inception':2010,
#     'Dune': 2021
# }

# #* region Read
# # 'Fight Club' anahtarında tutulan value ekrana yazdırın
# # Path - I
# print(
#     relase_year_movie['Fight Club']
# )
# # Path - II
# print(
#     relase_year_movie.get('Fight Club')
# )

# #* Get All Values
# for value in relase_year_movie.values():
#     print(value)

# #* Get All Keys
# for key in relase_year_movie.keys():
#     print(key)

# #* Get All Items
# for key, value in relase_year_movie.items():
#     print(
#         f'Movie Name: {key}\n'
#         f'Release Year: {value}'
#     )
# # endregion

# #* region Create Item
# relase_year_movie['Dune II'] = 2023
# print(relase_year_movie)
# # endregion

# # * region Update Item
# relase_year_movie.update({
#     'Dune II': 2024
# })
# print(relase_year_movie)
# # endregion

# #* region Delete
# del relase_year_movie['Dune II']
# print(relase_year_movie)
# # endregion


# products = [
#     {'name': 'Lenovo X1 Carbon', 'price': 110000},
#     {'name': 'Lenovo Thinkpad', 'price': 89000},
#     {'name': 'Macbook Pro', 'price': 250000},
#     {'name': 'Macbook Air', 'price': 125000},
#     {'name': 'Asus Zenbook', 'price': 150000},
#     {'name': 'Monster Huma', 'price': 55000}
# ]

# # Todo : products içindeki tüm ürünlerin fiyatlarını toplayalım

# # path I
# total_price = 0
# for product in products:
#    total_price += product.get('price')

# print(f"Total price : {total_price}")

# # path II

# total_price = sum(product.get('price') for product in products)
# print(f"Total Price : { total_price}")

# Todo : ürünlerin fiyat aralığı 100.000'den büyük olanları listeleyelim
# Path I
# for product in products:
#     if product.get('price') > 100.000:
#         print(product)

# Path II

# price_thershold = int(input("Enter Price Value : "))

# filtered_products = [product for product in products if product.get('price', 0) > price_thershold]

# for product in filtered_products:
#     print(
#         f"Product Name: {product['name']}\n"
#         f"Price: {product['price']}"
#    )

# Todo : Ürün adı içerisinde 'lenovo' geçen ve fiyat aralığı 100 bin ile 150 bin arasındaki ürünleri listele

# name_kwd = input('Enter Product Name \n (example: Lenovo) :')
# min_price = int(input("Min Price : "))
# max_price = int(input("Max Price : "))

# filtered_product = [
#     product for product in products
#     if name_kwd in product.get('name', 0) and
#     min_price < product.get('price') < max_price
# ]

# for product in filtered_product:
#      print(
#         f"Product Name: {product['name']}\n"
#         f"Price: {product['price']}")


# Todo aşağıdaki categories sözlüğüne:
# 1. yeni kayıt eklenecek (Create New Record)
# 1.1. id bilgisi 'd912b8cf-0b59-4efb-bfcf-17356dd59c9b' uuid modülünden faydalanarak yaratılacak
# 2. var olan bir kayıt güncellenecek (Update) --> kullanıcıdan id bilgisi alınacak ve ilgili kayıt güncelenecek
# 3. var olan bir kayıt silinecek (Delete) --> kullanıcıdan id bilgisi alınacak ve ilgili kayıt güncelenecek
# 4. Read operasyonları --> bütün kayıtlar listelenecek, kullanııdan ürün adı alınacak ve ilgli ürün listelenecek,

# from uuid import uuid4
# from pprint import pprint

# categories = {
#     'd912b8cf-0b59-4efb-bfcf-17356dd59c9b': {
#         'name': 'Boxing Gloves',
#         'description': 'Best boxing gloves'
#     },
#     '9ecfa748-ee8e-4ac3-a471-33e1fd9fe52c': {
#         'name': 'MMA Gloves',
#         'description': 'Best MMA gloves'
#     }
# }

# while True:
#     process = input('Type a process name: ')
#     match process:
#         case "create":
#             name  = input("Enter the category name : ")
#             description  = input("Enter the category description : ")
#             categories[str(uuid4())] = { "name" : name , "description" : description}
#             pprint(categories)
#         case "get all":
#             pprint (categories)
#         case "get by id":
#             get_by_id = input("Enter category id : ")
#             categories_filter_name = [category for category in categories.keys() if get_by_id in categories.get(None)]
#             pprint(categories_filter_name)
#         case "get by name":
#             get_by_name = input("Enter category name : ")
#             categories_filter_name = [category for category in categories.values() if get_by_name in category.get("name")]
#             pprint(categories_filter_name)
#         case "update":
#             update_id = input("Enter id : ")

#             if update_id in categories.keys():
#                 name  = input("Enter the category name : ")
#                 description  = input("Enter the category description : ")

#                 categories[update_id] = {"name" : name , "description" : description }
#             else:
#                 print("Category not found.")

#             pprint(categories)

            
#         case "delete":
#             pass
#         case _:
#             print("Invalid process type..!")