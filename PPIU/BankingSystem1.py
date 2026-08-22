class Bank_Account:
    def __init__(self):
        self.saving = self.saving
        self.saving1 = self.saving1
    def Create_Account(self):
        print("=== Create Account ===")
        global first_name
        first_name = str(input("Please enter your first name : "))
        global last_name
        last_name = str(input("Please enter your last name : "))
        while True:
            global phone_number
            phone_number = int(input("Please enter your phone_number(+885) "))
            if phone_number < 10000000 or phone_number > 999999999:
                print("Phone number is Wrong!")
                continue
            else:
                break
        while True:
            global password
            password = int(input("Please create your password(6 pin) : "))
            if password < 100000 or password > 999999:
                print("Try again!")
                print()
                continue
            else:
                break
        cofirm_password = int(input("Cofirm your password : "))
        while password != cofirm_password:
            print("Increct")
            print()
            cofirm_password = input("Cofirm your password : ")
        if cofirm_password == password:
            print("\n***You create an account successful***")
            print()
    def Login_Account(self):
        incorect = 0
        global  correct
        correct = 0
        print("=== Login Account ===")
        while incorect < 3:
            try:
                Enter_phone_number = int(input("Enter your phone number(+885) : "))
                Enter_password = int(input("Enter your password :"))
                if Enter_phone_number != phone_number or Enter_password:
                    incorect+=1
                    print("Increct")
                    print(f"Remaining Attempts : {3-incorect}")
                    print()
                    if incorect == 3:
                        print("*** Your account is locked ***".upper())
                        print()
                        break
                    else:
                        correct +=1
                        print()
                        print("=== Login Successfuly ===")
                        print(f"WELCOME {first_name.upper()} {last_name.upper()}")
                        print("Savings = 0.00 USD")
                        print("        = 0.00 KHR")
                        print()
                        break
            except:
                print("Account Not Found!")
                print("*** You Need To Create Account First! ***")
                print()
                break
    def selecte_saving(self):
        print("==== Select Saving ====")
        print("1, USD")
        print("2, KHR")
        print("3, Exit")
        global s1               
        s1 = input("Choose Your Selection : ")
    def use_saving(self):
        global s1
        if s1 == "1":
            print("*** Using Saving USD ***")
        elif s1 == "2":
            print("*** Using Saving KHR ***")
    def Deposit(self):
        while True:
            print("=== Deposit ===")
            print("1, For USD")
            print("2, For KHR")
            print("3, Exit")
            global s1
            s1 = input("Choose Your Selection : ")
            if s1 == "1":
                print("** Using Saving USD **")
            elif s1 == "2":
                print("** Using Saving KHR **")
            if s1 == "1":
                Amount_De = int(input("Input the Amount of deposit : "))
                if Amount_De <= 0:
                    print("Your Amount Must be Greather Than Zero!")
                    print()
                    break
                else:
                    print("Successfuly!")
                    self.saving+=Amount_De
                    self.Account()
                    break
            elif s1 == "2":
                Amount_De1 = int(input("Input the Amount of deposit : "))
                if Amount_De1 <= 0:
                    print("Your Amount Must be Greather Than Zero!")
                    print()
                    break
                else:
                    print("Successfuly!")
                    self.saving1+=Amount_De1
                    self.Accounts()
                    break
            else:
                print()
                break
    def withdraw(self):
        print("=== Withdraw ===")
        self.selecte_saving()
        if s1 == "1" or s1 == "2":
            self.use_saving()
            Amount_wi = int(input("Input Amount of withdraw : "))
            if Amount_wi <= 0:
                print("Amount Must be Greather than Zero!")
                print()
            elif s1 == "1":
                if Amount_wi > self.saving:
                    print("You Don't Have Enough Money")
                    self.Accounts()
                    print()
                else:
                    self.saving-=Amount_wi
                    print("Successfuly!")
                    self.Accounts()
            elif s1 == "2":
                if Amount_wi > self.selecte_saving1:
                    print("You Don't Have Money")
                    self.Accounts()
                    print()
                else:
                    self.saving1-=Amount_wi
                    print("Successfuly!")
                    self.Accounts()
        else:
            print()
    def Accounts(self):
        print("*** Saving ***")
        print(f"Saving = {self.saving} USD")
        print(f"       = {self.saving1} KHR")
        print()
    def transter(self):
        while True:
            print("==== Transfer =====")
            print("1, Your Own Account")
            print("2, Another Account")
            print("3, Exit")
            o = input("Choose Your Selection : ")
            if o == "2":
                print("*** To Another Account ***")
                print()
                self.selecte_saving()
                if s1 == "1" or s1 == "2":
                    self.use_saving()
                    account_number = int(input("Input Receive's Account number : "))
                    if account_number < 100000000 or account_number > 999999999 :
                        print("Wrong! Try Again!")
                        print()
                        break
                    else:
                        tranfer_Amount = int(input("Input Tranfer Amount : "))
                        if tranfer_Amount <= 0 :
                            print("Amount Must be Greather than Zero!")
                            print("Try Again!")
                            break
                        elif s1 == "1" and tranfer_Amount > self.saving :
                                print("You Don't Have Enough Money")
                                self.Accounts()
                                break
                        elif s1 == "2" and tranfer_Amount > self.saving1 :
                                print("You Don't Have Enough Money")
                                self.Accounts()
                                break
                        input_password = int(input("Input your password : "))
                        if password != input_password:
                                print("Wrong password! Can't Tranfer.")
                                self.Accounts()
                                break
                        if s1 == "1" :
                            self.saving-=tranfer_Amount
                            print("You Tranfer Successfuly!")
                            self.Accounts()
                            break
                        elif s1 == "2" :
                            self.saving1-=tranfer_Amount
                            print("You Tranfer Successfuly!")
                            self.Accounts()
                else :
                        print()
                        break
            elif o == "1":

                print("** To Own Account **")
                print()
                print("===== Tranfer From =====")
                print("1, From USD To KHR")
                print("2, From KHR To USD")
                print("3, Exit")
                s2 = input("Choose Your Selection : ")
                if s2 == "1" or s2 == "2":
                        if s2 == "1" :
                            print("** From USD To KHR **")
                        elif s2 == "2" :
                            print("** From KHR To USD **")
                        tranfer_Amount1 = int(input("Input Tranfer Amount : "))
                        if tranfer_Amount1 <= 0 :
                            print("Amount Must be Greather than Zero!")
                            print("Try Again!")
                            print()
                            break
                        elif s2 == "1" and tranfer_Amount1 > self.saving :
                                print("You Don't Have Enough Money")
                                print()
                                break
                        elif s2 == "2" and tranfer_Amount1 > self.saving1 :
                                print("You Don't Have Enough Money")
                                print()
                                break
                        input_password = int(input("Input your password : "))
                        if password != input_password:
                                print("Wrong password! Can't Tranfer.")
                                print()
                                break
                        else :
                                if s2 == "1" :
                                    self.saving-=tranfer_Amount1
                                    self.saving1+=tranfer_Amount1*4005
                                    print("You Tranfer Successfuly!")
                                    self.Accounts()
                                    print()
                                    break
                                elif s2 == "2" :
                                    self.saving1-=tranfer_Amount1
                                    x = tranfer_Amount1/4005
                                    self.saving+=round(x, 2)
                                    print("You Tranfer Successfuly!")
                                    self.Accounts()
                                    print()
                                    break
                else :
                        print()
                        break
            else :
                print()
                break
    def payment(self) :