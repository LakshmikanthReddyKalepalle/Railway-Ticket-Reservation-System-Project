# 5 Railway Ticket Reservation System Project

# import random

# ================================
# Passenger Class
# ================================
class Passenger:
    def __init__(self, name, age, gender, phone):
        self.name = name
        self.age = age
        self.gender = gender
        self.phone = phone

    def display(self):
        print(f"Name   : {self.name}")
        print(f"Age    : {self.age}")
        print(f"Gender : {self.gender}")
        print(f"Phone  : {self.phone}")


# ================================
# Train Class
# ================================
class Train:
    def __init__(self, number, source, destination, seats):
        self.number = number
        self.source = source
        self.destination = destination
        self.seats = seats

    def show_train(self):
        print(f"Train No    : {self.number}")
        print(f"From        : {self.source}")
        print(f"To          : {self.destination}")
        print(f"Seats Left : {self.seats}")
        print("-" * 30)


# ================================
# Ticket Class
# ================================
class Ticket:
    def __init__(self, train, passenger, pnr):
        self.train = train
        self.passenger = passenger
        self.pnr = pnr

    def show_ticket(self):
        print("\n===== TICKET DETAILS =====")
        print(f"PNR Number : {self.pnr}")
        print(f"Train No   : {self.train.number}")
        print(f"Route      : {self.train.source} ➝ {self.train.destination}")
        self.passenger.display()
        print("==========================\n")


# ================================
# Account Class
# ================================
class Account:
    def __init__(self, username, password):
        self.username = username
        self.password = password


# ================================
# Predefined Data
# ================================
accounts = [
    Account("user1", "1234"),
    Account("user2", "abcd")
]

trains = [
    Train("12001", "Hyderabad", "Bangalore", 10),
    Train("12002", "Hyderabad", "Chennai", 8),
    Train("12003", "Mumbai", "Delhi", 12)
]

used_pnrs = set()


# ================================
# Helper Functions
# ================================
def generate_pnr():
    while True:
        pnr = "random".randint(100000, 999999)
        if pnr not in used_pnrs:
            used_pnrs.add(pnr)
            return pnr


def login():
    username = input("Username: ")
    password = input("Password: ")

    for acc in accounts:
        if acc.username == username and acc.password == password:
            print("\nLogin successful!\n")
            return True

    print("\nInvalid login details!\n")
    return False


def signup():
    username = input("Choose use")