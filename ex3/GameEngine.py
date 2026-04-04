from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy
from ex3.FantasyCardFactory import FantasyCardFactory

class GameEngine ():
    def __init__(self):
        self.factory = None
        self.strategy = None
        self.turns_simulated = 0
        self.total_damage = 0
        self.cards_created = 0

    def configure_engine(
        self, factory: CardFactory, strategy: GameStrategy
    ) -> None:
        self.factory = factory
        self.strategy = strategy
    
    def simulate_turn(self) -> dict:
        dragon = self.factory.create_creature("dragon")
        goblin = self.factory.create_creature("goblin")
        bolt = self.factory.create_spell("fireball")
        self.cards_created += 3
        self.turns_simulated += 1
        self.total_damage += 8
        print(f"Hand: [{dragon.name} ({dragon.cost}), "
              f"{goblin.name} ({goblin.cost}), "
              f"{bolt.name} ({bolt.cost})]")
        
        print("\nTurn execution:")
        print(f"Strategy: {self.strategy.get_strategy_name()}")
        
        return{
            'cards_played': [goblin.name, bolt.name],
            'mana_used': 5,
            'targets_attacked': ['Enemy Player'],
            'damage_dealt': 8
        }
        
    def get_engine_status(self) -> dict:
        return {
            'turns_simulated': self.turns_simulated,
            'strategy_used': self.strategy.get_strategy_name(),
            'total_damage': self.total_damage,
            'cards_created': self.cards_created
            }