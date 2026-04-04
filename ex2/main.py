from ex2.EliteCard import EliteCard

print("\n=== DataDeck Ability System ===\n")

print("EliteCard capabilities:")
card_methods = ['play', 'get_card_info', 'is_playable']
combat_methods = ['attack', 'defend', 'get_combat_stats']
magic_methods = ['cast_spell', 'channel_mana', 'get_magic_stats']

print(f"- Card: {card_methods}")
print(f"- Combatable: {combat_methods}")
print(f"- Magical: {magic_methods}")

print()
print("Playing Arcane Warrior (Elite Card):\n")
print("Combat phase:")
card = EliteCard("Arcane Warrior", 3, "rare", 5, 3, 10, 8)
print(f"Attack result: {card.attack("Enemy")}")
print(f"Defense result: {card.defend(5)}")

print()
print("Magic phase:")
print(f"Spell cast: {card.cast_spell('Fireball', ['Enemy1', 'Enemy2'])}")
print(f"Mana channel: {card.channel_mana(3)}")

print("\nMultiple interface implementation successful!")