# account = {"owner":"cleopas","balance":100}
# def deposit(account, amount):
#     # account["owner"]
#     account["balance"] += 50
#     return account["owner"]
# deposit(account,50)
# print(account)
# account = {"owner": "cleopas", "balance": 100}

# def deposit(account, amount):
#     account["balance"] += amount
#     return account["balance"]

# new_balance = deposit(account, 50)

# print(account["owner"], new_balance)

# print(new_balance)
# account = {"owner": "cleopas", "balance": 100}
# def withdraw(account, amount):
#     if amount <= account["balance"]:
#         print(account["balance"] - amount)
#         # print(account["balance"])
#     else:
#         print("insulficient balance")
# withdraw(account, 50)
# print(account)

# class BankAcount:
#     def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance
#     def withdraw(self,amount):
#         if amount < self.balance:
#             print("insulficient balance")
#         else:
#             self.balance -= amount
#             print("new balance:", self.balance)
# alice = BankAcount("Alice",1000)
# alice.withdraw(5000)

# class Animal:
#     def __init__(self,name):
#         self.name = name

#     def speak(self):
#         print(f"{self.name} makes a sound")
# animal1 = Animal("dog")
# animal2 = Animal("Cat")
# animal3 = Animal("Cow")

# print(animal1.name)
# print(animal2.name)
# print(animal3.name)
# animal1.speak()
# animal2.speak()
# animal3.speak()  

# class Animal:
#     def __init__(self,name):
#         self.name = name

#     def speak(self):
#         return f"{self.name} makes a sound"
# animal1 = Animal("dog")
# animal2 = Animal("Cat")
# animal3 = Animal("Cow")

# Tri = f"{animal1.speak()}\n{animal2.speak()}\n{animal3.speak()}"
# print(Tri)

# print(animal1.name)
# print(animal2.name)
# print(animal3.name)
# print(animal1.speak())
# print(animal2.speak())
# print(animal3.speak())

# class Dog:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age

#     def bark(self):
#         print(f"{self.name} says woof!")

# Rex = Dog("Rex", 2)
# Bella = Dog("Bella", 5)
# max = Dog("max", 1)

# Rex.bark()
# Bella.bark()

# print(Rex.age)
# print(Bella.name)

# print(Rex)

class Emailer:
    def __init__(self,sender,name):
        self.sender = sender
        self.name = name


    def send(self, message,anything):
        print(f"from: {self.sender}")
        print(f"from: {message}{self.name} {anything}")

mess1 = Emailer("muasacleopas@gmail.com","voxwagon")

mess1.send("my car is  ", "suf")

# mess2 = Emailer("this is my only car")
# mess3 = Emailer("the son is very bright in school")

# mess1.send("joshua")

# mess2.send("i love patrolling around with a car")
# mess3.send("every silver linning has a story") 

# class Dog:
#     def speak(self,lion):
#         print("Woof!")

# dog1 = Dog()

# dog1.speak("cleopas")
        
    
        

