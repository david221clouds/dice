class Student:
    def __init__(self, name, age, year, options=None, account_balance=0):
        self.name = name.title()  # Capitalize first letter of name
        self.age = age
        self.year = year
    
        self.account_balance = float(account_balance)  # Ensure balance is float
        
    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive")
            return False
        if amount > self.account_balance:
            print("Insufficient funds")
            return False
            
        self.account_balance -= amount
        print(f"Withdrawal of ${amount:,.2f} was successful")
        print(f"Your new balance is ${self.account_balance:,.2f}")
        return True
        
    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive")
            return False
            
        self.account_balance += amount
        print(f"Deposit of ${amount:,.2f} was successful")
        print(f"Your new balance is ${self.account_balance:,.2f}")
        return True
    
    def student_info(self):
        info = [
            f"Name: {self.name}",
            f"Age: {self.age}",
            f"Year: {self.year}",
            f"Account Balance: ${self.account_balance:,.2f}"
        ]
        print("\n".join(info))

# Create students
students = [
    Student("anthony", 16, "Year 8", account_balance=1500),
    Student("jarad", 17, "Year 9", account_balance=2000),
    Student("higgins", 21, "Year 10", account_balance=3000)
]

# Display info and perform transactions
for student in students:
    student.student_info()
    print()  # Add blank line between students

# Perform transactions
students[0].withdraw(500)
students[1].withdraw(800)  
