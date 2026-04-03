from ex0.Card import Card
from ex2.Magical import Magical
from ex2.Combatable import Combatable

class EliteCard (Card, Magical, Combatable):
    def __init__(self, name, cost, rarity, attack_power, defense, hp):
        super().__init__(name, cost, rarity)

        self.attack = attack_power
        self.defense = defense
        self.hp = hp
    
    def play(self, game_state: dict)-> dict:
        pass
    
    def attack(self, target)-> dict:
        return {
            'attacker': self.name,
            'target' : target,
            'damage': self.attack,
            'combat_type': 'melee'
        }
        
        
    def defend(self, incoming_damage: int) -> dict:
        damage_blocked = min(self.defense, incoming_damage)
        damage_taken = incoming_damage - damage_blocked

        self.hp -= damage_taken
        still_alive = self.hp > 0

        return {
            'defender': self.name,
            'damage_taken': damage_taken,
            'damage_blocked': damage_blocked,
            'still_alive': still_alive
        }


    def cast_spell(self, spell_name: str, targets: list) -> dict:
        mana_used = 4
        self.mana -= mana_used

        return {
            'caster': self.name,
            'spell': spell_name,
            'targets': targets,
            'mana_used': mana_used
        }

    def channel_mana(self, amount: int)-> dict:
        self.mana += amount
        return{
            'channeled': amount,
            'total_mana': self.mana
        }
    
    def get_combat_stats(self)-> dict:
        pass

    def get_magic_stats(self)-> dict:
        pass