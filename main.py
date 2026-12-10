import random

# Startvärdena väljer du själv.

# def ammo_choise(ammo_choise):
#     input("ammo type ap or he")
#     own_APdmg 
#     own_HEdmg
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

ap_damage = damage_calculation(player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)

he_damage = damage_calculation(player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)


print("\nWelcome to BoatBatlr")

while True:
    game_ready = input("Play Y/N ").lower()
    if game_ready == "yes" or game_ready == "y":
        print("Starting level 1\n")
        break
    elif game_ready == "no" or game_ready == "n":
        print("You have no free will\n")
        break
    else:
        print("try again") 

print("a patrol boat approaches")

while patrol["hp"] > 0:
    kul_kod = chose_ammo().lower
    if chose_ammo() == "he":
        print (he_damage)
        patrol["hp"] -= he_damage * patrol["armour"]
        print(patrol["hp"])
    elif chose_ammo() == "ap":
        print(ap_damage)
        patrol["hp"] -= ap_damage
        print (patrol["hp"]-ap_damage)
    else:
        print("välj en ammo typ")

print("You won now a corvette arives")

while corvette["hp"] >= 0:
    kul_kod = chose_ammo().lower()
    if kul_kod == "he":
        print(he_damage)
        corvette["hp"] -= he_damage * corvette["armour"]
        print(corvette["hp"])
        Player["hp"] -= corvette["ap"]
        print (Player["hp"])
    elif kul_kod == "ap":
        print(ap_damage)
        corvette["hp"] -= ap_damage
        print(corvette["hp"])
        Player["hp"] -= corvette["ap"]
        print (Player["hp"])

print("You won again now a lightcriuser arrives")

while lightcruiser["hp"] > 0:
    kul_kod = chose_ammo().lower()
    if kul_kod == "he":
        print(he_damage)
        lightcruiser["hp"] -= he_damage * lightcruiser["armour"]
        print (lightcruiser["hp"])
    elif kul_kod == "ap":
        print(ap_damage)
        lightcruiser["hp"] -= ap_damage
        print(lightcruiser["hp"])

