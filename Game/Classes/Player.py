class Player:
    
    def __init__(self, hp, mxhp, mn, stmna):
        self.HP = hp
        self.MANA = mn
        self.STAMINA = stmna

        self.MAX_HP = mxhp
        self.ALIVE = self.HP <= 0

    def Get_player_info(self):
        return [self.HP, self.MANA, self.STAMINA]
    
    def Get_damage(self, damage):
        self.HP = self.HP - damage
        if not(self.ALIVE):
            self.HP = 0
    
    def Add_healh(self, health):
        self.HP = self.HP + health
        if self.HP > self.MAX_HP:
            self.HP = self.MAX_HP