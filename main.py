import random

# Startvärdena väljer du själv.

# def ammo_choise(ammo_choise):
#     input("ammo type ap or he")
#     own_APdmg 
#     own_HEdmg
patrol = {
    "hp" : 2,
    "armour" : 2.1,
    "ammo_type": {
        "ap": [1,3]
    },
}

corvette = {
    "hp" : 200,
    "armour" : 1.5,
    "ammo_types": {
        "ap" : [10,20],
        "he" : [3,7]
    }
}

lightcruiser = {
    "hp" : 250,
    "armour" : 1,
    "ammo_type" : {
        "ap": [50,75],
        "he": [40,60]
    }
}

heavycruiser = {
    "hp" : 750,
    "armour" : 0.2,
    "ammo types": {
        "ap" : [50, 120],
        "he": [75, 150]
    }
}

Player = {
    "hp" : 750,
    "armour" : 0.2,
    "ammo types": {
        "ap" : [50, 120],
        "he": [75, 150]
    }
}

battleship = {
    "hp": 750,
    "armour": 0.2,
    "ammo types": {
        "ap": [250, 400],
        "he":[300, 500]
    }
}

cuthulu = {
    "hp": 2500,
    "armour": 0.5,
    "attack":{
        "slash": [300, 600],
        "bash": [600, 750]
    }
    
}

def chose_ammo() -> str:
    choises = ["ap", "he"]
    choise = ""
    while choise not in choises:
        choise = input("chose ammo [ap or he]:")

    return choise

player = heavycruiser

def damage_calculation(player, enemy) -> int:
    ammo_choise = chose_ammo()

    damage_range = player["ammo types"][ammo_choise]

    ap_damage = random.randint(damage_range[0], damage_range[1]) 
    
    he_damage = random.randint(damage_range[0], damage_range[1]) * enemy["armour"]

    return ap_damage or he_damage

ap_damage = damage_calculation(player, patrol or corvette or lightcruiser or heavycruiser or battleship or cuthulu)

print (ap_damage)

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

while True:
    ammo_choise = input("Load HE or AP ").lower()
    if ammo_choise == ("he") or ammo_choise == ("high explosive"):
        print("You load HE\n")
        break
    elif ammo_choise == ("ap") or ammo_choise == ("armour piercing"):
        print("You load AP rounds\n")
        break
    else:
        print("pick an ammo type")

while True:
    aiming = input("aim front or backside of patrol boat ").lower()
    if aiming == ("back") or aiming == ("backside"):
        print("You aim your cannons towards the back of the boat and fire\n")
    elif aiming == ("front") or aiming == ("frontside"):
        print("You aim at the front of the boat and fire\n")
    else:
        print("pick somewhere to aim")
