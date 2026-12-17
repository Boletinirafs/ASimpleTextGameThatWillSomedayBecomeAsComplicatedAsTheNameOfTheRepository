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

enemyClasses = Enemy.__subclasses__()

