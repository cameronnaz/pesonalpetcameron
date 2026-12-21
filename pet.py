def personalpet():
    class Hero:                          
        def __init__(self, name, money, hp=100): 
            self.name = name                    
            self.money = money
            self.hp = hp

    def potion(self):                    
        self.hp += 10

    athena = Hero("Athena", 500)                 
    athena.potion()                            
    print(athena.hp)                            