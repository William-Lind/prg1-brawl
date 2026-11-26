import random
light_cruiser = {
    "hp": 250,
    "armour": 1,
    "ammo_types": {
        "he": [40, 60],
        "ap": [50, 75]
    },
}


def choose_ammo() -> str:
    possible_choices = ["ap", "he"]
    choice = ""
    while choice not in possible_choices:
        choice = input("Välj din ammo[ap, he]: ")

    return choice


player = light_cruiser


def calculate_damage(player, enemy) -> float:
    ammo_choice = choose_ammo()

    damage_ranges = player["ammo_types"][ammo_choice]

    damage = random.randint(damage_ranges[0], damage_ranges[1])  * enemy["armour"]

    return damage


damage = calculate_damage(player, light_cruiser)

print(damage)
