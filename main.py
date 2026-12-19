import os
from src.mechanics import Dice, Adventure,ForcedExit
from src.player import Player,CharacterCreation,playerClassesDict
import src.enemy as enemy
from src.enemy import Entities

ForcedExit()
currentRun = Adventure()
player = Player()

CharacterCreation.choosingName(player)
CharacterCreation.choosingClass(player)

while True:
    input()
    os.system('cls')
    currentRun.lookForTrouble()
    print(Entities.spawnRandomEnemy())
    print(player.playerClass)
    print(player.userName)  


 








    
