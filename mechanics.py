from random import randint
import enemy
from enemy import enemyClasses
import json

class Dice:

    @staticmethod
    def roll(range):
        number = randint(1,range)
        print(number)
        return number

    @staticmethod
    def rollD4():
        number = randint(1,4)
        print(number)
        return number

    @staticmethod
    def rollD6():
        number = randint(1,6)
        print(number)
        return number

    @staticmethod
    def rollD8():
        number = randint(1,8)
        print(number)
        return number
    
    @staticmethod
    def rollD10():
        number = randint(1,10)
        print(number)
        return number

    @staticmethod
    def rollD20():
        number = randint(1,20)
        print(number)
        return number

class Entities:

    with open('nameVariation.json','r') as document:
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
        choice = enemyClasses[randint(1,len(enemyClasses))-1]
        newEntity = choice()
        newEntity.name = f'{newEntity.name} {Entities.randomName}'
        return newEntity


