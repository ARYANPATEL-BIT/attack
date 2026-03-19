from Enemy import *

class Zombie(Enemy):

    def __inti__(self, health_points, attack_damage):
        super().__inti__(type_of_enemy = 'Zombie'
                         ,health_points = health_points, 
                         attack_damage = attack_damage)
    def talk(self):
        print('Grumbling...')

    
