import random
import time
# Startvärdena väljer du själv.

# def ammo_choise(ammo_choise):

patrol = {
    "hp" : 2,
    "armour" : 2.1,
    "ap": (1,3)
}

corvette = {
    "hp" : 200,
    "armour" : 1.5,
    "ap" : 16
    }

lightcruiser = {
    "hp" : 250,
    "armour" : 1,
    "ap": 60
}

heavycruiser = {
    "hp" : 750,
    "armour" : 0.2,
    "ap" : 100
    }

Player = {
    "hp" : 750,
    "armour" : 0.2, 
    "ammo types" : {
        "ap" : [50, 120],
        "he": [75, 150]
    },
}


battleship = {
    "hp": 750,
    "armour": 0.2,
        "ap": 300
}

cuthulu = {
    "hp": 2500,
    "armour": 0.5,
        "bonk": 400
    }


player = Player

def chose_ammo() -> str:
    choises = ["ap", "he"]
    choise = ""
    while choise not in choises:
        choise = input("chose ammo [ap or he]:")

    return choise

choise = chose_ammo()

def damage_calculation(player, enemy) -> int:
    ammo_choise = chose_ammo()

    damage_range = player["ammo types"][ammo_choise]

    ap_damage = random.randint(damage_range[0], damage_range[1]) 
    
    he_damage = random.randint(damage_range[0], damage_range[1]) * enemy["armour"]

    return ap_damage or he_damage

ap_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
he_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)


print("\nWelcome to BoatBatlr")
while Player["hp"] > 0:
    while True:
        ap_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        he_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        game_ready = input("Play Y/N ").lower()
        if game_ready == "yes" or game_ready == "y":
            print("Starting level 1\n")
            break
        elif game_ready == "no" or game_ready == "n":
            print("You have no free will\n")
            break
        else:
            print("try again") 

    print("\na patrol boat approaches\n")

    while patrol["hp"] > 0:
        kul_kod = chose_ammo().lower()
        ap_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        he_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        if chose_ammo() == "he":
            print("\nyour damage")
            print (he_damage)
            patrol["hp"] -= he_damage * patrol["armour"]
            print("enemy hp")
            print(patrol["hp"])
        elif chose_ammo() == "ap":
            print("your damage")
            print(ap_damage)
            patrol["hp"] -= ap_damage
            print("enemy hp")
            print (patrol["hp"])
        else:
            print("välj en ammo typ")

    print("\nYou won now a corvette arives\n")

    while corvette["hp"] >= 0 and Player["hp"] >0:
        ap_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        he_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        kul_kod = chose_ammo().lower()
        if kul_kod == "he":
            print("\nyour damage")
            print(he_damage)
            corvette["hp"] -= he_damage * corvette["armour"]
            print("enemy hp")
            print(corvette["hp"])
            Player["hp"] -= corvette["ap"]
            print("ditt liv")
            print (Player["hp"])
        elif kul_kod == "ap":
            print("your damage")
            print(ap_damage)
            corvette["hp"] -= ap_damage
            print("enemy hp")
            print(corvette["hp"])
            Player["hp"] -= corvette["ap"]
            print("ditt liv")
            print (Player["hp"])

    print("\nYou won again now a lightcriuser arrives\n")

    while lightcruiser["hp"] > 0 and Player["hp"] >0:
        ap_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        he_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        kul_kod = chose_ammo().lower()
        if kul_kod == "he":
            print("\nyour damage")
            print(he_damage)
            lightcruiser["hp"] -= he_damage * lightcruiser["armour"]
            print("enemy hp")
            print (lightcruiser["hp"])
            Player["hp"] -= lightcruiser["ap"]
            print("ditt liv")
            print (Player["hp"])
        elif kul_kod == "ap":
            print("your damage")
            print(ap_damage)
            lightcruiser["hp"] -= ap_damage
            print("enemy hp")
            print(lightcruiser["hp"])
            Player["hp"] -= lightcruiser["ap"]
            print("ditt liv")
            print (Player["hp"])

    print ("\nYou won now the heavycruiser has found you\n")

    while heavycruiser["hp"] > 0 and Player["hp"] >0:
        ap_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        he_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        kul_kod = chose_ammo().lower()
        if kul_kod == "he":
            print("\nyour damage")
            print(he_damage)
            heavycruiser["hp"] -= he_damage * heavycruiser["armour"]
            print("enemy hp")
            print(heavycruiser["hp"])
            Player["hp"] -= heavycruiser["ap"]
            print("ditt liv")
            print (Player["hp"])
        elif kul_kod == "ap":
            print("your damage")
            print(ap_damage)
            heavycruiser["hp"] -= ap_damage
            print("enemy hp")
            print(heavycruiser["hp"])
            Player["hp"] -= heavycruiser["ap"]
            print("ditt liv")
            print(Player["hp"])

    print("\nYou won but the battleship found you it's over\n")

    while battleship["hp"] > 0 and Player["hp"] >0:
        ap_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        he_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        kul_kod = chose_ammo().lower()
        if kul_kod == "he":
            print("\nyour damage")
            print(he_damage)
            battleship["hp"] -= he_damage * battleship["armour"]
            print("enemy hp")
            print(battleship["hp"])
            Player["hp"] -= battleship["ap"]
            print("ditt liv")
            print (Player["hp"])
        elif kul_kod == "ap":
            print("your damage")
            print(ap_damage)
            battleship["hp"] -= ap_damage
            print("enemy hp")
            print(battleship["hp"])
            Player["hp"] -= battleship["ap"]
            print("ditt liv")
            print(Player["hp"])

    print("\ncuthulu found you gg\n")

    while cuthulu["hp"] > 0 and Player["hp"] >0: 
        ap_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        he_damage = damage_calculation(Player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)
        kul_kod = chose_ammo().lower()
        if kul_kod == "he":
            print("\nyou damage")
            print(he_damage)
            cuthulu["hp"] -= he_damage * cuthulu["armour"]
            print("enemy hp")
            print(cuthulu["hp"])
            Player["hp"] -= cuthulu["ap"]
            print("ditt liv")
            print (Player["hp"])
        elif kul_kod == "ap":
            print("your damage")
            print(ap_damage)
            cuthulu["hp"] -= ap_damage
            print("enemy hp")
            print(cuthulu["hp"])
            Player["hp"] -= cuthulu["ap"]
            print("ditt liv")
            print(Player["hp"])
if Player["hp"] < 0:
    print("du dog")
    print("alexsander was here")
time.sleep(10)

sigma = 67
while True:
    sigma = sigma * 999
    print(sigma)
