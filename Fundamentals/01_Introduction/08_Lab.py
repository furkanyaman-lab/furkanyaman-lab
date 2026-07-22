
#! Zip Fonksiyonu

# names = ["A.", "A. E.", "Furkan"]
# ages = [36,32,25]
# occupation = ["teacher", "doctor", " lawyer - developer"]

# result = list(
#     zip(names,ages,occupation)
# )
# print(result)

#* eksik index olduğu yerde listeyi kırpar ve geçerli değerler için eşleştirme yapar

from random import randint

# TODO : Ratgele 10 tane sayı ile number_1 ve number_2 doldurulacak
#* aynı indexte depolanan değerler topalnarak sonuçları liste olarak verilecek

# number_1 = [randint(1,101) for _ in range(100)]
# number_2 = [randint(1,101) for _ in range(10)]

# temp_lst = list(

#     zip(number_1, number_2)
# )
# print(temp_lst)

# result = [x + y for x,y in temp_lst]

# print(result)

#? SOrunu çözerken ilk olarak "neye ihtiyacım var?" sorusunu sorarak adım adım ilerlemek gerekir


#! Unzip

# lst = [('Ayhan', 36, 'teacher'), ('Ahmet Ensar', 32, 'doctor'), ('Furkan', 25, ' lawyer - developer')]

# names,ages, occupation = zip(*lst)

# print(names)
# print(ages)
# print(occupation)

# todo : index ve itemi dönen print

# lst = ['Ayhan', 'Ahmet Ensar', 'Furkan']

# print(
#     list(zip(range(len(lst)), lst))
#)
#! Transpose

# character_1 = "xyz"
# character_2 = "xyz"

# print(
#     list(
#         zip(character_1,character_2)
#     )

# )

# matrix = [
#     [randint(1,101) for _ in range(5)],
#     [randint(1,101) for _ in range(5)],
#     [randint(1,101) for _ in range(5)]
# ]

# print(
#     list(
#         zip(matrix[0],matrix[1],matrix[2])

#     )
# )

# ya da 

# print(list(zip(*matrix)))

#? list vs tuple
#? prons & cons
#? dictionary, built - in, CRUD operasyonlar