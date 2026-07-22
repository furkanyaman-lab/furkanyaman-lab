
#! Filter Function

# fruits = [
#     "Apple", "Banana", "Orange", "Strawberry", "Grape",
#     "Pineapple", "Mango", "Blueberry", "Watermelon", "Peach",
#     "Cherry", "Pear", "Plum", "Raspberry", "Kiwi",
#     "Lemon", "Lime", "Avocado", "Pomegranate", "Coconut"
# ]

# print(

# list(filter(lambda fruit : "an" in fruit , fruits))

# )

# lst = [None, "tuple", 1.37 , 3, "a", 9]

# numbers = list(


#     filter(lambda x : isinstance(x, (int, float)), lst) # isinstance fonksiyonu şart sağlandığında true değeri döner. bu yüzden true değeri doğrudan listeye eklenir
# )

# print(numbers)

# mails = ['burak.yilmaz@outlok.com', 'savage@mail.com', 'bear@', 'beast@com.xyz', 'burak@gmail.com']

# value_mails = list(

# filter(lambda mail: mail.endswith(".com"), mails )

# )
# print(value_mails)

# some_values = ["123", "burak", "zxt", "234", "984"]

# int_values = list(

#     filter(str.isdigit, some_values)
# )
# print(int_values)


# -100 ile 100 arasında rastgele sayılar ile 1000 elemanlı liste oluşturalım

# numbers = [randint(-100,101) for i in range(1000)]


#? yukarıda oluşturulan liste içersiindeki pozitif olan sayıları ayıklayarak yeni bir liste oluştur


# todo : Path I --> List Comprehension

# positive_numbers = [number for number in numbers if number >0]
# print(positive_numbers)
# todo : Path II --> Filter()

# lst_temp = filter(lambda x: x > 0 , numbers)
# positive_numbers = list(lst_temp)
# print(positive_numbers)

# todo : Path III --> for - if
# positive_numbers = []
# for i in numbers:
#     if i >0:
#         positive_numbers.append(i)
# print(positive_numbers)

# todo : Filter fonksiyonu ile çift sayıları filtreleyrek ekrana yazdırıalım

# even_number = filter(lambda x: x%2 == 0, numbers)
# even_number_lst = list(even_number)
# print(even_number_lst)


# import time
# import tracemalloc
# tracemalloc.start()
# from random import randint

# # Todo : 100.000 rastgele sayı üretilerek liste oluşturulacak
# #* Path I(list comprehension), Path II(filter() fonksiyonu), Path III(for loop) ile time ve memory cost hesaplayarak ekrana rapor yazdırılacak



# snapshot1 = tracemalloc.take_snapshot()

# start = time.time_ns()
# numbers = [randint(-100,101)for number in range(100000)]
# end = time.time_ns()


# print(f"Create Numbers Time Performance : {(end-start) / 1000000000} second")

# #* Path I :

# start_1 = time.time_ns()
# positive_numbers_path1 = [number for number in numbers if number>0]
# end_1 = time.time_ns()

# print(f"Path I Time Performance : {(end_1 - start_1) / 1000000000} second")

# #* Path II :

# start_2 = time.time_ns()
# list(filter(lambda x: x >0, numbers))
# end_2 = time.time_ns()

# print(f"Path II Time Performance : {(end_2 - start_2) / 1000000000} second")

# #* Path III:

# start_3 = time.time_ns()
# positive_numbers = []
# for number in numbers:
#     if number>0:
#         positive_numbers.append(number)
# end_3 = time.time_ns()

# print(f"Path III Time Performance : {(end_3 - start_3) / 1000000000 } second")

# snapshot2 = tracemalloc.take_snapshot()

# stats = snapshot2.compare_to(snapshot1, 'lineno')


# for stat in stats[1:5]:
#     line = str(stat)
#?     if ":439" in line:
#         print(f"Create Number Memory Test : {line[-15:]}")
#?     elif ":448" in line:
#         print(f"Path I Memory Test : {line[-15:]}")
#?     elif ":455" in line:
#         print(f"Path II Memory Test : {line[-15:]}")
#?     elif ":467" in line:
#         print(f"Path III Memory Test : {line[-15:]}")

#! Bencmark Test 
#* 1.000.000 sayı üretilerek 3 farklı yöntemle(List Comprehension, Filter() ve For loop yapısı) 
#* pozitif olup olmadığını kontrol eden kod bloklarının zaman ve memory testini yapmak

# from random import randint
# import time
# import tracemalloc

# tracemalloc.start()
# t1 = time.time_ns()

# numbers = (randint(-100,101) for number in range(1000000))

# # method = "List Comprehension"
# # positive_number = [number for number in numbers if number >0]

# # method = "Filter Function"
# # positive_number = list(filter(lambda x: x > 0, numbers))

# method = "For Loop"
# positive_number = []
# for number in numbers:
#     if number > 0:
#         positive_number.append(number)

# print(positive_number)


# t2 = time.time_ns()
# current, peak = tracemalloc.get_traced_memory()
# tracemalloc.stop()

# time_test = (t2-t1)/1000000000
# memory_test = peak / (1024*1024)

# print(
#     f"Method : {method}\n"
#     f"Time : {time_test} second\n"
#     f"Peak Memory : {memory_test} MB"
# )


"""
=================================
Method : List Comprehension
Time : 2.1836132 second
Peak Memory : 3.9749412536621094 MB

=================================
Method : Filter Function
Time : 2.1478849 second
Peak Memory : 3.9750099182128906 MB

=================================
Method : For Loop
Time : 2.1973237 second
Peak Memory : 3.9747962951660156 MB 

"""
