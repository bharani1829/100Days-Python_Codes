art = '''
             __  __                                    
   ___ ___  / _|/ _| ___  ___  
  / __/ _ \| |_| |_ / _ \/ _ \  
 | (_| (_) |  _|  _|  __/  __/ -------MACHINE
  \___\___/|_| |_|  \___|\___| 
⠀⠀⠀⠀⠀⠀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⢀⢔⡽⠟⠛⠉⠙⠛⠻⣄⠀⣀⣤⣶⠶⣦⣄⠀⠀⠀⠀⠀⠀
⠀⣠⠷⠋⠀⠀⠀⠀⠀⠀⠀⠀⣿⣸⠁⠀⠀⠀⠈⠻⣿⡄⠀⠀⠀
⢸⣿⠃⠀⠀⠀⠀⠀⢸⡀⠀⣼⢸⣇⠀⠀⠀⠀⠀⠀⢸⣷⠀⠀⠀
⢸⣿⡀⠀⠀⠀⠀⠀⠀⠙⠋⠁⠀⠙⠛⠋⠀⠀⠀⠀⣼⡏⠀⠀⠀
⠀⢿⢷⣱⢄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣮⡿⠋⠀⠀⠀⠀
⠀⠀⠙⠽⣿⣾⣿⣤⣶⣤⣀⠀⠀⠀⡠⣪⠷⠛⠁⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠈⠉⠉⠙⣛⣿⣦⣀⣀⣿⡃⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣤⠖⠋⠉⠀⠀⠹⣷⣿⡏⠈⠉⠓⢦⡄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣾⡁⠀⠀⠀⠀⠀⠀⠘⡏⠓⠀⠀⠀⠀⣿⣿⠀⠀⠀⠀
⠀⠀⠀⠀⢨⣛⣦⣤⣀⣀⣀⠀⠀⢀⣀⣀⣠⡤⣾⣫⣴⠾⠿⣷⡄
⠀⠀⠀⠀⠘⣿⣿⣷⣾⣿⣿⣿⣿⣿⣿⣿⣷⢇⣿⣿⠁⠀⠀⣽⡏
⠀⠀⠀⠀⢀⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⣸⣿⠇⢀⣠⡾⠋⠀
⢀⣠⡶⠚⠉⠀⠻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠛⠚⠉⠱⣦⣄⠀
⣾⣿⡄⠀⠀⠀⠘⢷⣭⣟⣛⣿⣿⢿⣛⣫⣵⠞⠀⠀⠀⠀⣸⡿⣷
⠙⢿⣿⣶⣤⣄⣀⠀⠀⠈⠉⠉⠉⠉⠉⠁⠀⠀⠀⠀⢠⣾⣿⡿⠀
⠀⠀⠈⠉⠛⠛⠿⠿⠿⠿⠿⣿⣿⣿⠿⠿⠿⠿⠛⠛⠛⠉⠀⠀⠀

'''
print(art)


menu = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18
        },
        "cost": 450
    },

    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24
        },
        "cost": 600
    },

    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24
        },
        "cost": 300
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100
}

machine = True

def espresso(amount):
    if resources["water"]<50:
        print("Insufficient Water")
    elif resources["coffee"]<18:
        print("Insufficient Coffee")
    elif amount != menu['espresso']['cost']:
        print("Insufficient Amount")
    elif amount == menu['espresso']['cost']:
        print("Here is Your Order Enjoyy !")
    

def cappuccino(amount):
    if resources["water"]<250:
        print("Insufficient Water")
    elif resources["milk"]<100:
        print("Insufficient Milk")
    elif resources["coffee"]<24:
        print("Insufficient Coffee")
    elif amount != menu['cappuccino']['cost']:
        print("Insufficient Amount")
    elif amount == menu['cappuccino']['cost']:
        print("Here is Your Order Enjoyy !")
    

def latte(amount):
    if resources["water"]<200:
        print("Insufficient Water")
    elif resources["milk"]<150:
        print("Insufficient Milk")
    elif resources["coffee"]<24:
        print("Insufficient Coffee")
    elif amount != menu['latte']['cost']:
        print("Insufficient Amount")
    elif amount == menu['latte']['cost']:
        print("Here is Your Order Enjoyy !")
    

def report():
    print(f"Avaliable Milk : {resources["milk"]}")
    print(f"Avaliable Water : {resources["water"]}")
    print(f"Avaliable Coffee : {resources["coffee"]}")
    
while machine == True:
    choice = input("What do you want report or Order or e(wanna end): ").lower()
    if choice == "order":
        print("The Available Flavours Are : \n Cappuccino($300) \t espresso($450) \t latte($600)")
        order = input("Which Flavour do you want?: ").lower()
        ten = int(input("How many 10 notes : "))
        twenty = int(input("How many 20 notes : "))
        fifty = int(input("How many 50 notes : "))
        hun = int(input("How many 100 notes : "))

        amount = ten*10 + twenty*20+fifty*50+hun*100


        if order == "espresso":
            espresso()
            resources["water"] -= menu['espresso']["ingredients"]["water"]
            resources["coffee"] -= menu['espresso']["ingredients"]["coffee"]
        elif order == "cappuccino":
            cappuccino()
            resources["water"] -= menu['cappuccino']["ingredients"]["water"]
            resources["coffee"] -= menu['cappuccino']["ingredients"]["coffee"]
            resources["milk"] -= menu['cappuccino']["ingredients"]["milk"]
        elif order == "latte":
            latte(amount)
            resources["water"] -= menu['latte']["ingredients"]["water"]
            resources["coffee"] -= menu['latte']["ingredients"]["coffee"]
            resources["milk"] -= menu['latte']["ingredients"]["milk"]

    elif choice == "report":
        report()
    elif choice == "e":
        machine = False

        

