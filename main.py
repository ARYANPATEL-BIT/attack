from Enemy import *
from Zombie import *
from Oger import *

enemy = Enemy('Zombie', 10, 1)
big_zombie = Enemy('Big Zombie', 100, 10)
# enemy.type_of_enemy = 'Zombie'
# # enemy2 = Enemy()
# # enemy2.health_points = 100

# # print(enemy1.health_points)
# # print(enemy2.health_points)


# print(f'{enemy.type_of_enemy} has {enemy.health_points} health points and can do an attack of {enemy.attack_damage}')
print(enemy.talk())
