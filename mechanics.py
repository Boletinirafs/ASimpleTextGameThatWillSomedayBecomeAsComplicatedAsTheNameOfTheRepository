from random import randint

class Dice:

    @staticmethod
    def roll(range):
        number = randint(1,range)
        return number

    @staticmethod
    def rollD4():
        number = randint(1,4)
        return number

    @staticmethod
    def rollD6():
        number = randint(1,6)
        return number

    @staticmethod
    def rollD8():
        number = randint(1,8)
        return number
    
    @staticmethod
    def rollD10():
        number = randint(1,10)
        return number

    @staticmethod
    def rollD20():
        number = randint(1,20)
        return number

class Adventure:

    def __init__(self):
        self._confidence = 0.4

    @property
    def confidence(self):
        return self._confidence

    @confidence.setter
    def confidence(self,value):
        self._confidence = value

    def confidenceIncrease(self):
        self._confidence = min(round(((self._confidence)*1.05),2),0.7)

    def lookForTrouble(self):
        dangerCheck = Dice.roll(100)
        if (self.confidence*100) > dangerCheck:
            if Dice.rollD20()%2==0:
                print("good encounter")
            else:
                print('bad encounter')

            print(dangerCheck)
            print('------------')

        else:
            print('no encounter')
            print(dangerCheck)
            print('------------')

        self.confidenceIncrease()


startAdventure = Adventure()

startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
startAdventure.lookForTrouble()
