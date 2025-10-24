
class Farmer:
    def __init__(self):
        self.xp = 0
        self.level = 1
        self.xp_next_level = 100
    
    def add_xp(self, amount):
        self.xp += amount
        
        while self.xp >= self.xp_next_level:
            self.level_up()
    
    def level_up(self):
        self.xp -= self.xp_next_level
        self.level += 1
        self.xp_next_level += 50
    
    
    def get_info(self):
        return f"Niveau {self.level} | XP: {self.xp}/{self.xp_next_level}"