class Bank_Account:
    def __init__(self, saving, saving1):
        self.saving = saving
        self.saving1 = saving1
    def Create_Account(self):
        print("=== Create Account ===")
        global first_name
        first_name = str(input("Please enter your first name : "))
        global last_name
        last_name = str(input("Please enter your last name : "))
        while True:
            global phone_number
            phone_number = int(input("Please enter your phone_number(+855) "))
            if phone_number < 10000000 or phone_number > 999999999 :
                print("Phone number is Wrong!")
                continue
            else:
                break
        while True:
            global password
            password = int(input("Please create your password(6 pin) : "))
            if password <100000 or password > 999999:
                print("Try again!")
                print()
                continue
            else :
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
        global correct
        correct = 0
        print("=== Login Account ===")
        while incorect < 3:
            try:
                Enter_phone_number = int(input("Enter your phone number(+855) : "))
                Enter_password = int(input("Enter your password : "))
                if Enter_phone_number != phone_number or Enter_password != password:
                    incorect+=1
                    print("Increct")
                    print(f"Remaining Attempts : {3-incorect}")
                    print()
                    if incorect == 3:
                        print("** Your accoun is locked **".upper())
                        print()
                        break
                else:
                    correct += 1
                    print()
                    print("=== Login Successfuly ===")
                    print(f"WELCOME {first_name.upper()} {last_name.upper()}")
                    print("Savings = 0.00 USD")
                    print("        = 0.00 KHR")
                    print()
                    break
            except:
                print("Account Not Found!")
                print("** You Need To Create Account First! **")
                print()
                break
    def selecte_saving(self) :
            print("===== Select Saving =====")
            print("1, USD")
            print("2, KHR")
            print("3, Exit")
            global s1
            s1 = input("Choose Your Selection : ")
    def use_saving(self) :
        global s1
        if s1 == "1" :
            print("** Using Saving USD **")
        elif s1 == "2" :
            print("** Using Saving KHR **")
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
            if s1 == "1" :
                Amount_De = int(input("Input the Amount of deposit : "))
                if Amount_De <= 0 :
                    print("Your Amount Must be Greather Than Zero!")
                    print()
                    break
                else :
                    print("Successfuly!")
                    self.saving+=Amount_De
                    self.Accounts()
                    break
            elif s1 == "2" :
                Amount_De1 = int(input("Input the Amount of deposit : "))
                if Amount_De1 <= 0 :
                    print("Your Amount Must be Greather Than Zero!")
                    print()
                    break
                else :
                    print("Successfuly!")
                    self.saving1+=Amount_De1
                    self.Accounts()
                    break
            else :
                print()
                break
    def Withdraw(self):
        print("=== Withdraw ===")
        self.selecte_saving()
        if s1 == "1" or s1 == "2" :
            self.use_saving()
            Amount_wi = int(input("Input Amount of withdraw : "))
            if Amount_wi <= 0:
                print("Amount Must be Greather than Zero!")
                print()
            elif s1 == "1" :
                if Amount_wi > self.saving :
                    print("You Don't Have Enough Money")
                    self.Accounts()
                    print()
                else :
                    self.saving-=Amount_wi
                    print("Successfuly!")
                    self.Accounts()
            elif s1 == "2" :
                if Amount_wi > self.saving1 :
                    print("You Don't Have Enough Money")
                    self.Accounts()
                    print()
                else :
                    self.saving1-=Amount_wi
                    print("Successfuly!")
                    self.Accounts()
        else :
            print()
    def Accounts(self):
        print("*** Savings ***")
        print(f"Savings = {self.saving} USD")
        print(f"        = {self.saving1} KHR")
        print()
    def transfer(self) :
        while True:
            print("===== Transfer =====")
            print("1, Your Own Account")
            print("2, Another Account")
            print("3, Exit")
            o = input("Choose Your Selection : ")
            if o == "2" :
                print("** To Another Account **")
                print()
                self.selecte_saving()
                if s1 == "1" or s1 == "2" :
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
        while True:
            op = ["====== Payment ======",
                  "1, Electricity Bill",
                  "2, Water Bill",
                  "3, Internet Bill",
                  "4, Mobile Top Up ",
                  "5, Exit"]
            for i in op:
                print(i)
            print()
            choise = input("Choose Your Selection : ")
            if choise == "1":
                print("** Electricity Bill **")
                self.selecte_saving()
                if s1 == "1" or s1 == "2" :
                    self.use_saving()
                    E_Amount = int(input("Input Your Electricity Bill Amount : "))
                    if E_Amount <= 0:
                        print("Amount Must be Greather than Zero!")
                        print("Try Again!")
                        break
                    if s1 == "1" :
                        if E_Amount > self.saving :
                            print("You Don't Have Enough Money")
                            print()
                            break
                    elif s1 == "2" :
                        if E_Amount > self.saving1 :
                            print("You Don't Have Enough Money")
                            print()
                            break
                    input_password = int(input("Input your password : "))
                    if password != input_password:
                            print("Wrong password! Try Again!")
                            print()
                            break
                    else :
                            if s1 == "1" :
                                self.saving-=E_Amount
                                print("Successfuly!")
                                self.Accounts()
                                print()
                                break
                            elif s1 == "2" :
                                self.saving1-=E_Amount
                                print("Successfuly!")
                                self.Accounts()
                                print()
                                break
                else :
                    print()
                    break
            elif choise == "2" :
                print("** Water Bill **")
                self.selecte_saving()
                if s1 == "1" or s1 == "2":
                    self.use_saving()
                    W_Amount = int(input("Input Your Water Bill Amount : "))
                    if W_Amount <= 0:
                        print("Amount Must be Greather than Zero!")
                        print("Try Again!")
                        break
                    if s1 == "1" :
                        if W_Amount > self.saving :
                            print("You Don't Have Enough Money")
                            print()
                            break
                    if s1 == "2" :
                        if W_Amount > self.saving1 :
                            print("You Don't Have Enough Money")
                            print()
                            break
                    
                    input_password = int(input("Input your password : "))
                    if password != input_password:
                            print("Wrong password! Try Again!")
                            print()
                            break
                    else :
                            if s1 == "1" :
                                self.saving-=W_Amount
                                print("Successfuly!")
                                self.Accounts()
                                print()
                                break
                            elif s1 == "2" :
                                self.saving1-=W_Amount
                                print("Successfuly!")
                                self.Accounts()
                                print()
                                break
                else :
                    break
            elif choise == "3":
                print("** Internet Bill **")
                self.selecte_saving()
                if s1 == "1" or s1 == "2" :
                    self.use_saving()
                    I_Amount = int(input("Input Your Internet Bill Amount : "))
                    if I_Amount <= 0:
                        print("Amount Must be Greather than Zero!")
                        print("Try Again!")
                        break
                    if s1 == "1" :
                        if I_Amount > self.saving :
                            print("You Don't Have Enough Money")
                            print()
                            break
                    if s1 == "2" :
                        if I_Amount > self.saving1 :
                            print("You Don't Have Enough Money")
                            print()
                            break
                    input_password = int(input("Input your password : "))
                    if password != input_password:
                            print("Wrong password! Try Again!")
                            print()
                            break
                    else :
                            if s1 == "1":
                                self.saving-=I_Amount
                                print("Successfuly!")
                                self.Accounts()
                                print()
                                break
                            elif s1 == "2" :
                                self.saving1-=I_Amount
                                print("Successfuly!")
                                self.Accounts()
                                print()
                                break
                else :
                    print()
                    break
            elif choise == "4":
                print("** Mobile top up **")
                self.selecte_saving()
                if s1 == "1" or s1 == "2" :
                    Enter_phone_number = int(input("Enter your phone number(+855) : "))
                    if Enter_phone_number < 10000000 or Enter_phone_number > 999999999 :
                        print("Phone number is Wrong!")
                        break
                    else :
                        Amount = float(input("Input Amount($) : "))
                        if Amount < 1 :
                            print(f"You can not top up with {Amount}$")  
                            break   
                        if s1 == "1" :   
                            if Amount > self.saving :
                                print("You Don't Have Enough Money")
                                break
                        if s1 == "2" :   
                            if Amount > self.saving1 :
                                print("You Don't Have Enough Money")
                                break
                        input_password = int(input("Input your password : "))
                        if password != input_password:
                                print("Wrong password! Try Again!")
                                print()
                                break
                        else :
                                if s1 == "1" :
                                    self.saving-=Amount
                                    print("Successfuly!")
                                    self.Accounts()
                                    print()
                                    break
                                elif s1 == "2" :
                                    self.saving1-=Amount*4005
                                    print("Successfuly!")
                                    self.Accounts()
                                    print()
                                    break
                else :
                    print()
                    break

            else :
                print("Exited")
                print()
                break

b = Bank_Account(0.00, 0.00)
while True:
    print("====== Welcome to our bank ======".upper())
    options = ["1, Creat Account",
               "2, Login Account",
               "3, Exit"]
    for i in options:
        print(i)
    choose_option = (input("Choose an option : "))
    if choose_option == "1":
        print()
        (b.Create_Account())
    elif choose_option == "2":
        print()
        (b.Login_Account())
        if correct == 1:
            while True:
                print("=====Please Choose an action=====")
                Actions = ["1, Deposit Money",
                        "2, Withdraw Money",
                        "3, Transfer Money",
                        "4, Payment Money",
                        "5, Exit"]
                for i in Actions:
                    print(i)
                global choose_action
                choose_action = ((input("Choose an action : ")))
                print()
                if choose_action == "1":
                    (b.Deposit())
                elif choose_action == "2":
                    (b.Withdraw())
                elif choose_action == "3":
                    (b.transfer())
                elif choose_action == "4":
                    (b.payment())
                elif choose_action == "5":
                    print()
                    break
                else:
                    print("Invalid choid. Please try again")
                    continue
    elif choose_option == "3":
        try:
            print()
            print(f"Thank you {first_name} {last_name}".upper())
            print("Exiting Programe........")
            break
        except:
            print()
            print("Thank you".upper())
            print("Exiting Programe........")
            break
    else:
        print("Invalid choise\n")
        continue

