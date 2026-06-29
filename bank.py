print("================== welcome to our ATM ==================")
username=input("enter your user name:-- ")
account_number=input("enter your account number:- ")
account_type=input("enter your account type (SAVINGS/CURRENT):- ")
ifsccode=input("enter your IFSCcode:- ")


if username == "rao":
     print("let's move to next step")   
else:
     print("wronge username entered")
     exit()
     

password=int(input("ENTER YOUR PASSWORD:-- "))
if password == 12345678:
     print("WELCOME SIR")
else: 
    print("wronge password")
    exit()


balance = 10000

while True:
           print("\n /\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/\/")
           print("1. check balance")
           print("2. deposit money")
           print("3. withdraw money")
           print("4. exit")
           choise = input("enter your choise:- ")
           if choise == "1" :
               print("Your current account balance is:-- ",balance)
           elif choise == "2" :
               deposited_money=int(input("enter amount you want to add:- "))
               balance = (deposited_money + balance)
               print(deposited_money,"has been added to your account\n Your updated balance is:-- ",balance)
           elif choise =="3" :
               withdraw_moneyamount=int(input("enter amount you want to withdraw:- "))
               if withdraw_moneyamount > balance:
                       print("insufficient balance")
               else:
                balance=( balance - withdraw_moneyamount)
                print(withdraw_moneyamount,"has been deducted from your account\n Your updated account balance is:-- ",balance)
           elif choise =="4" :
               print("thank you for using our bank ")
               exit()
           else: print("wrong choise")