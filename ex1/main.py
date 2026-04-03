from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck

print("\n=== DataDeck Deck Builder ===\n")

Bolt = SpellCard('Lightning Bolt', 3,'Common','damage')
Crystal = ArtifactCard('Mana Crystal', 2, 'Common', 5, 'Permanent: +1 mana per turn')
dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)

deck_inst = Deck()

deck_inst.add_card(dragon)
deck_inst.add_card(Crystal)
deck_inst.add_card(Bolt)

print("Building deck with different card types...")
print(f"Deck stats: {deck_inst.get_deck_stats()}\n")

game_state = {"mana": 10}
print("Drawing and playing cards:\n")

while True:
    card = deck_inst.draw_card()

    if card is None:
        break

    if isinstance(card, SpellCard):
        print(f"Drew: {card.name} (Spell)")
    elif isinstance(card, CreatureCard):
        print(f"Drew: {card.name} (Creature)")
    elif isinstance(card, ArtifactCard):
        print(f"Drew: {card.name} (Artifact)")

    result = card.play(game_state)
    print(f"Play result: {result}\n")
    
print("Polymorphism in action: Same interface, different card behaviors!")
