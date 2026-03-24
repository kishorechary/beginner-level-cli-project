# -*- coding: utf-8 -*-
"""
Created on Tue Mar 24 18:01:54 2026

@author: KISHORE
"""

#banking system 
'''
#feature 
 create account
deposit  
withdraw
check_balance
delete_account

'''

accounts=[]

def create_account():
    name=input("enter the name : ").lower()
    balance=int(input("enter the balance: "))
    Type=input("enter the account type(savings/current): ")
    
    account={"name":name,"balance":balance,"type":Type}
    
    accounts.append(account)
    print("account created successfully!")
    
#create_account()    

def deposit():
    name=input("enter the account holder name: ")
    deposit_amount=int(input("enter the amount: "))
    for i in accounts:
        if i["name"].lower()==name.lower():
            i["balance"] += deposit_amount
            print(f"total amount: {i['balance']}")
            print("amount successfully deposited! ")
            return
    print("account not found!")
#deposit()
        


def withdraw():
    name=input("enter the account holder_name : ")
    withdraw_amount=int(input("enter the withdraw_amount: "))
    for i in accounts:
        if i["name"].lower()==name.lower():
            
            if i["balance"] < withdraw_amount:
                print("insufficant balance!")
                return
            i["balance"] -= withdraw_amount
            print(f"balance amount: {i['balance']}")
            print(f"successfully withdraw amount: {i['balance']}")
            return
    print("invalid ")
        
        
#withdraw()           


def check_balance():
    name=input("enter the account holder name: ")
    for i in accounts:
        if i["name"].lower()==name.lower():
            print(f"balance amount: {i['balance']}")
            return
    print('invalid account')
    
#check_balance()

def delete_account():
    name=input("enter the account holder name: ")
    for i in accounts:
        if i["name"].lower()==name.lower():
            accounts.remove(i)
            print("account deleted successfully!")
            return
    print("invald account holder!")
    
#delete_account()


while True:
    print("----Banking system----")
    print("1.create_account")
    print("2.deposit")
    print("3.withdraw")
    print("4.check_balance")
    print("5.delete_account")
    print("6.exit")
    choice=int(input("enter the number:  "))
    
    if choice==1:
        create_account()
    elif choice==2:
        deposit()
    elif choice==3:
        withdraw()
    elif choice ==4:
        check_balance()
    elif choice==5:
        delete_account()
    elif choice==6:
        print("exiting")
    else:
        print("invalid choice!")
    


    