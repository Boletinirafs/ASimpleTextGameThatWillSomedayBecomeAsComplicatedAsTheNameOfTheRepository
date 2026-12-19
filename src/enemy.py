import json
from random import randint

class Enemy:
    pass

class Goblin(Enemy):  

    nextId = 1

    def __init__(self,name='Goblin',ad=10,hp=100):
        self.name = name
        self.ad = ad            
        self.hp = hp
        self.id = f'Gb-{Goblin.nextId}'
        Goblin.nextId += 1

class Bandit(Enemy):  

    nextId = 1

    def __init__(self,name='Bandit',ad=10,hp=200):
        self.name = name
        self.ad = ad            
        self.hp = hp
        self.id = f'Bd-{Bandit.nextId}'
        Bandit.nextId += 1

enemySubClasses = Enemy.__subclasses__()

class Entities:

    with open('data/nameVariation.json','r') as document:
        data = json.load(document)
        namesVariations = data['names']
        randomName = namesVariations[randint(0,len(namesVariations)-1)]

    @staticmethod
    def spawnEnemy(type):
        newEntity = type()
        newEntity.name = f'{newEntity.name} {Entities.randomName}'
        return newEntity

    @staticmethod
    def spawnRandomEnemy():
        choice = enemySubClasses[randint(1,len(enemySubClasses))-1]
        newEntity = choice()
        newEntity.name = f'{newEntity.name} {Entities.randomName}'
        return newEntity

