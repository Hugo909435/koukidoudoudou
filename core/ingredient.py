
class Ingredient:
    def __init__(self, ingredient_type, unlock_level=1):
        self.type = ingredient_type
        self.unlock_level = unlock_level
        
        if ingredient_type == "blé":
            self.xp = 1
            self.respawn_time = 0
        elif ingredient_type == "carotte":
            self.xp = 8
            self.respawn_time = 0
        elif ingredient_type == "patate":
            self.xp = 30
            self.respawn_time = 2
        elif ingredient_type == "tomate":
            self.xp = 50
            self.respawn_time = 2
        elif ingredient_type == "ananas":
            self.xp = 1000
            self.respawn_time = 3
        elif ingredient_type == "brocolis":
            self.xp = 100
            self.respawn_time = 3
        elif ingredient_type == "fraise":
            self.xp = 150
            self.respawn_time = 4
        elif ingredient_type == "maïs":
            self.xp = 200
            self.respawn_time = 4
        elif ingredient_type == "coton":
            self.xp = 300
            self.respawn_time = 10
        
        self.available = True
        self.timer = 0
    
    def is_unlocked(self, farmer_level):
        return farmer_level >= self.unlock_level
    
    def harvest(self, farmer_level):
        if not self.is_unlocked(farmer_level) or not self.available:
            return 0
        
        self.available = False
        self.timer = self.respawn_time
        return self.xp
    
    def update(self, delta_time):
        if not self.available:
            self.timer -= delta_time
            if self.timer <= 0:
                self.available = True
                self.timer = 0