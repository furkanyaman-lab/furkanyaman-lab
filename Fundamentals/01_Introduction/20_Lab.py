# burak_account = {
#     'account no': '3336752',
#     'password': '123',
#     'balance': 2000,
#     'additional balance': 1000
# }

# hakan_account = {
#     'account no': '8260811',
#     'password': '546',
#     'balance': 3000,
#     'additional balance': 1000
# }

# ipek_account = {
#     'account no': '3894268',
#     'password': '987',
#     'balance': 4000,
#     'additional balance': 1000
# }

# users = [burak_account, hakan_account, ipek_account]

# def get_valid_answer(question: str, valid_options: tuple) -> str:
#     question += f' ({", ".join(valid_options)}): '
    
#     response = input(question)
    
#     while response.lower() not in valid_options:
#         print('Please type the valid options..!')
#         response = input(question)
    
#     return response

# def account_information(account: dict):
#     print(
#         f'Account No: {account["account no"]}\n'
#         f'Balance: {account["balance"]}\n'
#         f'Additional Balance: {account["additional balance"]}'
#     )

# def withdraw_money(account: dict, amount: int):
#     if account['balance'] >= amount:
#         account['balance'] -= amount
#         account_information(account=account)
#     else:
#         total_balance = account['balance'] + account['additional balance']
        
#         if total_balance >= amount:
#             used_additional_balance = get_valid_answer(question='Insufficen balance..!\nDo you want to use additional balance?', valid_options=("y", "n"))
            
#             match used_additional_balance:
#                 case 'y':
#                     detech_amount = amount - account['balance']
#                     account['balance'] = 0
#                     account['additional balance'] -= detech_amount
#                     account_information(account=account)
#                 case 'n':
#                     print('Transaction has been cancaled..!')
#                     account_information(account=account)
#         else:
#             print(
#                 'Insufficent balance..!\n'
#                 'Transaction has been cancaled..!'
#             )
#             account_information(account=account)

# withdraw_money(account=ipek_account, amount=4500)

# ipek_account --> balance=0, additional balance=500
# def deposit_money(account: dict, amount: int, transection_name : 'owner'):
#     account['balance'] += amount
#     if account['additional balance'] < 1000:
#         short = 1000 - account['additional balance']
#         if account['balance'] >= short:
#             account['balance'] -= short
#             account['additional balance'] += short
#         else:
#             value = account['balance']
#             account['additional balance'] += value
#             account['balance'] -= value

#         if transection_name == 'owner': 
#             account_information(account=account)

# deposit_money(account=ipek_account, amount=1000)

# def havale_eft(account1: dict, account2: dict, amount: int):
#     account1_value =  account1['account no'][0]
#     account2_value =  account2['account no']
#     if account2_value.startswith(account1_value):
#         total_balance = account1['balance'] + account1['additional balance']
#         if amount <= total_balance:
#             withdraw_money(account1,amount)
#             deposit_money(account2,amount, transection_name= 'eft')
#             print(f"Hesabınızdan {account2['account no']} nolu hesaba {amount} TL aktarılmıştır")
#         else:
#             print(f"Hesabınızdan yeterli bakiye bulunmamaktadır.")
#             account_information(account1)
#     else:
#         eft_question = get_valid_answer(question='"Farklı bankaya para göndermeye çalışıyorsunuz. Bunun için sizden 10 TL ücret alınacaktır. \n Devam etmek istiyor musunuz? "', valid_options=("y", "n"))
#         total_balance = account1['balance'] + account1['additional balance'] + 10
#         match eft_question:
#                 case 'y':
#                     total_balance = account1['balance'] + account1['additional balance'] + 10
#                     if amount <= total_balance:
#                         withdraw_money(account1,(amount + 10))
#                         deposit_money(account2,amount, transection_name= 'eft')
#                         print(f"Hesabınızdan {account2['account no']} nolu hesaba {amount} TL aktarılmıştır")
#                     else:
#                         print(f"Hesabınızdan yeterli bakiye bulunmamaktadır.")
#                         account_information(account1)  
                    
#                 case 'n':
#                     print('Transaction has been cancaled..!')
#                     account_information(account=account1)
    

# havale_eft(account1=ipek_account, account2=burak_account , amount=5000)

# def login(account_no: str, password: str) -> dict | None:
#     for user in users:
#         if user.get('account no') == account_no and user.get('password') == password:
#             return user
    
#     return None

# def main():
#     counter = 3
#     while counter > 0:
#         login_account = login(
#             account_no=input('Account No: '),
#             password=input('Password: ')
#         )

#         if login_account is not None:
#             print(f'Welcome, {login_account["account no"]}')

#             while True:
#                 transaction_no = input('Transaction No: ')

#                 if transaction_no == '1':
#                     withdraw_money(
#                         account=login_account,
#                         amount=int(input('Amount: '))
#                     )
#                 elif transaction_no == '2':
#                     deposit_money(
#                         account=login_account,
#                         amount=int(input('Amount: '))
#                     )
#                 elif transaction_no == '3':
#                     who = int(input('0 - > Burak \n 1 -> Hakan \n 2 - > İpek'))
#                     if users[who] != login_account:
#                         havale_eft(
#                             account1 =login_account,
#                             account2 = users[who],
#                             amount =int(input('Amount: '))
#                         )
#                     else:
#                         print("Kendinize para gönderemezsiniz")
#                 elif transaction_no == 4:
#                     account_information(account=login_account)
#                 else:
#                     print('Please enter the valid transaction number..!')
#         else:
#             print('Invalid Credentials..!')
#             counter -= 1
# main()

