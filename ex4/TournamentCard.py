from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable

class TournamentCard (Card, Combatable, Rankable):
    def __init__(self, name: str, cost: int, rarity: str, attack_power: int, defense_power: int, base_rating: int):
        super().__init__(name, cost, rarity)
        self.attack_power = attack_power
        self.defense_power = defense_power
        self.base_rating = base_rating
        self.id = f"{name.split()[-1].lower()}_001"
        self.wins = 0
        self.losses = 0
    
    def play(self, game_state: dict)-> dict:
        pass

    def attack(self, target)-> dict:
        pass
    
    def calculate_rating(self)-> int:
        return self.base_rating

    def get_combat_stats(self) -> dict:
        return {
            "attack_power": self.attack_power,
            "defense_power": self.defense_power
        }
    
    def defend(self, incoming_damage: int)-> dict:
        pass

    def update_wins(self, wins: int)-> None:
        self.wins += wins
        self.base_rating += 16

    def update_losses(self, losses: int)-> None:
        self.losses += losses
        self.base_rating -= 16
    
    def get_rank_info(self) -> dict:
        return {
            'rating': self.base_rating,
            'record': f"{self.wins}-{self.losses}"
        }