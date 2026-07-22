

#! Any fonksiyonu
# numbers = [3,45,2,56,7]

# result = any(number > 50 for number in numbers)

# print(result)

# programming_language = ["python", "java", "go" ]

# print(

#     any(pl == "python" for pl in programming_language)
# )
# print(

#     any(pl == "c#" for pl in programming_language)
# )

# passwords = ["12s", "123" , "987"]

# print(

#     any(ch.isalpha() for password in passwords for ch in password)

# )

#! password is valid
#? en az 16 karakterli olsun
#* en az bir büyük harf bir küçük harf olsun
#? en az bir noktalama işareti olsun
#* en az bir tane rakam olsun
#todo : HINT : String kütüphanesinde noktalama işaretleri hazır olarak var
#todo : Sample PWD: beast?Beast1beast

# from string import punctuation
# password = input("Password : ")

# if(
#     len(password) < 16 or   
#     not any(ch.isupper() for ch in password) or
#     not any(ch.islower() for ch in password) or
#     not any(ch.isdigit() for ch in password) or
#     not any(ch in punctuation  for ch in password)
# ):
#     print("Invalid password..!")
# else:
#     print("Valid Password !")