from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
import random

class Deck():
    
    def __init__(self):
        self.list_cards = []

    def add_card(self, card: Card) -> None:
        self.list_cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        for card in self.list_cards:
            if card.name == card_name:
                self.list_cards.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        random.shuffle(self.list_cards)

    def draw_card(self) -> Card:
        if len(self.list_cards) == 0:
            return None

        return self.list_cards.pop()

    def get_deck_stats(self) -> dict:
        total_cards = len(self.list_cards)
        total_cost = 0
        creatures = 0
        spells = 0
        artifacts = 0
        for card in self.list_cards:
            total_cost = total_cost + card.cost
            if isinstance(card, CreatureCard):
                creatures += 1
            if isinstance(card, SpellCard):
                spells += 1
            if isinstance(card, ArtifactCard):
                artifacts += 1
        if total_cards == 0:
            avg_cost = 0.0
        else:
            avg_cost = total_cost / total_cards
        return {
            'total_cards': total_cards,
            'creatures': creatures,     
            'spells': spells,      
            'artifacts': artifacts,
            'avg_cost': int(avg_cost * 10) / 10
        }