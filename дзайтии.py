class Player:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage
        self.inventory = []

    def attack(self, enemy):
        enemy.hp = enemy.hp - self.damage
        print(self.name, "ударил", enemy.name)

    def add_item(self, item):
        self.inventory.append(item)
        print(item.name, "добавлн в инв")

    def show_inventory(self):
        print("Инв игрока:")

        for item in self.inventory:
            print(item.name, "-", item.value)


class Enemy:
    def __init__(self, name, hp, damage):
        self.name = name
        self.hp = hp
        self.damage = damage

    def attack(self, player):
        player.hp = player.hp - self.damage
        print(self.name, "ударил", player.name)


class Item:
    def __init__(self, name, value):
        self.name = name
        self.value = value


player = Player("Андрійко", 100, 20)

enemy = Enemy("Зомбак", 80, 15)

sword = Item("Меч", 100)
potion = Item("Зелье", 50)

player.add_item(sword)
player.add_item(potion)

print()

player.show_inventory()
print("")
print("Бой начался!")
print("")
while player.hp > 0 and enemy.hp > 0:

    player.attack(enemy)
    print(enemy.name, "hp:", enemy.hp)

    if enemy.hp <= 0:
        print(enemy.name, "проиграл")
        break

    enemy.attack(player)
    print(player.name, "hp:", player.hp)

    if player.hp <= 0:
        print(player.name, "проиграл")
        break