import random,time,pandas as pd
bank={
    "data":[],
    "hs":[]

}
def login(bank):
    
    def ac(bank,account):

        for index,value in enumerate(bank["data"]):
            if bank["data"][index][2]  == account or bank["data"][index][1] == account :
                print("Your is succefuly login...")
                def balance(bank,index):
                    pin=int(input("Enter PIN:"))
                    if bank["data"][index][4]==pin:
                        print("Balance :",bank["data"][index][5])
                    else:
                        print("Sorry wrong PIN")
                def deposit(bank,index):
                    pin=int(input("Enter PIN:"))
                    if bank["data"][index][4]==pin:
                        amount=int(input("Enter Amount:"))
                        bank["data"][index][5]+= amount
                        l=bank["data"][index][1]
                        for index1,value in enumerate(bank["hs"]):
                            if bank["hs"][index1][0]==l:
                                bank["hs"][index1].append("Deposit amount:{amount} date:{time.strftime('%D:%M:%Y')}")
                        print(f"Total amount is :{bank["data"][index][5]}")
                    else:
                        print("Sorry wrong PIN")
                def withdraw(bank,index):
                    pin=int(input("Enter PIN:"))
                    if bank["data"][index][4]==pin:
                        amount=int(input("Enter amount with draw:"))
                        if bank["data"][index][5]>=amount:
                            bank["data"][index][5]=bank["data"][index][5]-amount
                            l=bank["data"][index][1]
                            for index1,value in enumerate(bank["hs"]):
                                if bank["hs"][index1][0]==l:
                                    bank["hs"][index1].append("Withdraw amount:{amount} date:{time.strftime('%D:%M:%Y')}")
                            print("Balance amount:",bank["data"][index][5])
                        else:
                            print("You have no minimum amount...")
                    else:
                        print("Sorry wrong PIN")
                def transfer(bank):
                    s=int(input("Enter Form amount number:"))
                    amount=int(input("Enter Amount to transfer:"))
                    found=0
                    for index,value in enumerate(bank["data"]):
                        if bank["data"][index][1] == s:
                            if bank["data"][index][5]>=amount:
                                t=int(input("Enter To account number:"))
                                bank["data"][index][5]=bank["data"][index][5]-amount
                                for index1 ,value1 in enumerate(bank["data"]):
                                    if bank["data"][index1][1]==t:
                                        bank["data"][index1][5]= bank["data"][index][5]+amount
                                        l=bank["data"][index][1]
                                        for index1,value in enumerate(bank["hs"]):
                                            if bank["hs"][index1][0]==l:
                                                bank["hs"][index1].append("Deposit amount:{amount} date:{time.strftime('%D:%M:%Y')}")
                                        found=1
                                        break
                    if found==1:
                        print(f"Tranfer amount {amount} from {bank["data"][index][1]} to {bank["data"][index1][1]}")
                    else:
                        print("sorry error occures...")
                def history(bank,index):
                    s=int(input("Enter account Number:")) 
                    if bank["data"][index][1]== s:
                        for i in bank["hs"][index]:
                            print(i)
                        print("____________________________________________________________________________________")
                    else:
                        print("sorry invalid...")
                def pin(bank,index):
                    found=0
                    s=int(input("Enter account Number:")) 
                    # for index,value in bank["data"]:
                    if bank["data"][index][1]== s:
                        u=int(input("Enter old pin :"))
                        if  bank["data"][index][4]== u:
                            r=int(input("Enter New PIN :"))
                            bank["data"][index][4]=r
                            found=1
                    if found==1:
                        print("PIN is succefully change")
                    else:
                        print("sorry Invalid")
                while True:
                        print("1.Check balaance\n2.Deposit\n3.Withdraw\n4.Transfer Money\n5.Trnasaction History\n6.chamge PIN\n7.Logout\n")
                        s=int(input())
                        match s:
                            case 1:
                                balance(bank,index)
                            case 2:
                                deposit(bank,index)
                            case 3:
                                withdraw(bank,index)
                            case 4:
                                transfer(bank)
                            case 5:
                                history(bank,index)
                            case 6:
                                pin(bank,index)
                            case 7:
                                break



    print("Login with.....")
    print("Acoount number OR phone Number")
    s=int(input(""))   
    account=int(input("Enter account Number :"))
    ac(bank,account)

def create(bank):
    name=str(input("Enter holder name:"))
    accountnumber=random.randint(1000000000,9999999999)
    phone_number=int(input("Enter phone number :"))
    place=str(input("Enter place of holder:"))
    pin=random.randint(100000,999999)
    balance=0000
    bank["data"].append([name,accountnumber,phone_number,place,pin,balance])
    bank["hs"].append([f"Account Number:{accountnumber} Date :{time.strftime("%D:%M:%Y")}"])
    print(f"Your account Number is {accountnumber}")
    print("PIN number :",pin)
    print("...congraguletion your account is created")
    
    


while True:
    print("1.create acoount\n2.login\n3.exit\n")
    s=int(input(""))
    match s:
        case 1:
            create(bank)
        case 2:
            login(bank)
        case 3:
            break

    