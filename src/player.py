import os

class Player:

    _userName = ''
    _playerClass = ''

    def __init__(self,name=''):
        self.name = name

    @property
    def userName(self):
        return self._userName

    @userName.setter
    def userName(self,value):
        self._userName = value

    @property
    def playerClass(self):
        return self._playerClass

    @playerClass.setter
    def playerClass(self,value):
        self._playerClass = value

class Rogue(Player):

    def __init__(self,ad=40,hp=150):
        super().__init__()
        self.ad=ad
        self.hp=hp

class Warrior(Player):

    def __init__(self,ad=20,hp=300):
        super().__init__()
        self.ad=ad
        self.hp=hp

playerSubClasses = Player.__subclasses__()
playerClassesDict = {
    thisClass.__name__ : thisClass for thisClass in playerSubClasses
}

class CharacterCreation:

    def choosingName(player):
        nameConfirmation = False
        while not nameConfirmation:
            player.userName = input('Who are you?\n')
            os.system('cls')
            confirmation = input(f'So you are {player.userName}, right? - [Y/N]\n')
            if confirmation.upper() == 'Y' or confirmation.upper() == 'YES':
                nameConfirmation = True
                os.system('cls')
            elif confirmation.upper() == 'N' or confirmation.upper() == 'NO':
                os.system('cls')
                print("So let's try again")
                pass
            else:
                os.system('cls')
                print('Please, type like a human would')
                pass

    def choosingClass(player):
        while player.playerClass not in playerClassesDict:
            print('What class do you choose?')
            print('-------------------------')
            for i in playerClassesDict:
                print(f'- {i}') 
            print('-------------------------')
            player.playerClass = input('Choice: ')
            os.system('cls')

        print(f'You have chosen the class: {player.playerClass}')


