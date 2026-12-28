s='''
1.credit 
2.debit
3.mini stament
4.exit
'''
Amount=2000
name= "prakash"
Password=123
user_name=input("enter the username")
Password=input ("enter the password")
if name == user_name and Password==Password:
    print(s)
    option=int(input("Enter the option"))
    if option==1:
          credit_amount=float(input("Enter the amount:"))
          print("amount after credit:",Amount)
    else:
        print("incorrect")

