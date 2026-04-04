from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine

print("\n=== DataDeck Game Engine ===\n")
print("Configuring Fantasy Card Game...")

Factory = FantasyCardFactory()
Strategy =  AggressiveStrategy()

print(f"Factory: {type(Factory).__name__}")
print(f"Strategy: {type(Strategy).__name__}")
print(f"Available types: {Factory.get_supported_types()}")

print("\nSimulating aggressive turn...")
engine = GameEngine()
engine.configure_engine(Factory, Strategy)
print(f"Actions: {engine.simulate_turn()}")

print()
print("Game Report:")
print(engine.get_engine_status())
print()

print("Abstract Factory + Strategy Pattern: Maximum flexibility achieved!")