users = {
    'user01': {'pin': 2258, 'initialamount': 10000},
    'user02': {'pin': 9500, 'initialamount': 1000},
    'user03': {'pin': 9122, 'initialamount': 5000}
}

print("Welcome Our ATM")

pin = int(input("Enter your Pin Number : "))

if pin not in [user['pin'] for user in users.values()]:
    print("Invalid Pin  Number")

else:
    for user in users.values():
        if user['pin'] == pin:
            account = user
            break

    while True:
        print("\n1. Balance Enquiry")
        print("2. Withdraw")
        print("3. Deposit")

        choice = input("Enter your Choice(1/2/3): ")

        if choice == '1':
            print("Amount:", account['initialamount']) 

        elif choice == '2':
            amount = int(input("Enter your Withdrawl Amount: "))

            if amount > account['initialamount']:
                print("InSufficient Balance")
            else:
                account['initialamount'] -= amount
                print(f"Get your {amount}")

        elif choice == '3':
            amount = int(input("Enter your Deposite Amount: "))
            account['initialamount'] += amount
            print(f"{amount} Added Successfully!...")

        else:
            print("Give a Valid Choice (1/2/3)")
            print("Thank You Come Again!... ")
            break



#OUTPUT:
Enter your Pin Number : 2258

1. Balance Enquiry
2. Withdraw
3. Deposit
Enter your Choice(1/2/3): 1
Amount: 10000

1. Balance Enquiry
2. Withdraw
3. Deposit
Enter your Choice(1/2/3): 2
Enter your Withdrawl Amount: 15000
InSufficient Balance

1. Balance Enquiry
2. Withdraw
3. Deposit
Enter your Choice(1/2/3): 2
Enter your Withdrawl Amount: 8000
Get your 8000

1. Balance Enquiry
2. Withdraw
3. Deposit
Enter your Choice(1/2/3): 1
Amount: 2000

1. Balance Enquiry
2. Withdraw
3. Deposit
Enter your Choice(1/2/3): 3
Enter your Deposite Amount: 500
500 Added Successfully!...

1. Balance Enquiry
2. Withdraw
3. Deposit
Enter your Choice(1/2/3): 1
Amount: 2500

1. Balance Enquiry
2. Withdraw
3. Deposit
Enter your Choice(1/2/3): 6
Give a Valid Choice (1/2/3)
Thank You Come Again!...



#POLYMORPHISM:


class Student:
    def study(self):
        print("Student is studying")

class Teacher:
    def study(self):
        print("Teacher is Teaching")

obj1=Student()
obj2=Teacher()

obj1.study()
obj2.study()

#OUTPUT:
Student is studying
Teacher is Teaching
