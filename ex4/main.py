from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform

print("\n=== DataDeck Tournament Platform ===\n")

print("Registering Tournament Cards..\n")

dragon = TournamentCard("Fire Dragon", 5, "Legendary", 7, 5, 1200)
wizard = TournamentCard("Ice Wizard", 4, "Epic", 4, 3, 1150)
platform = TournamentPlatform()
cards = [dragon, wizard]

for card in cards:
    name = card.name
    platform.register_card(card)
    print(f"{name} (ID: {name.split()[-1].lower()}_001)")
    
    interfaces = [cls.__name__ for cls in card.__class__.__bases__]
    print(f"- Interfaces: [{', '.join(interfaces)}]")
    print(f"Rating: {card.get_rank_info()['rating']}")
    print(f"Record: {card.get_rank_info()['record']}")
    print()

print("Creating tournament match...")
print(f"Match result: {platform.create_match(dragon.id, wizard.id)}")

platform.get_leaderboard()
print()
print(f"Platform Report:\n{platform.generate_tournament_report()}")

print("\n=== Tournament Platform Successfully Deployed! ===")
print("All abstract patterns working together harmoniously!")