from Enemy import *

class Oger(Enemy):

    def __inti__(self, health_points, attack_damage):
        super().__inti__(type_of_enemy = 'Zombie'
                         ,health_points = health_points, 
                         attack_damage = attack_damage)
    def talk(self):
        print('Oger is slamming hands all around')