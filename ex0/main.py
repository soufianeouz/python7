from ex0.CreatureCard import CreatureCard

if __name__ == "__main__":
    print("\n=== DataDeck Card Foundation ===\n")
    print("Testing Abstract Base Class Design:\n")

    dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
    goblin = CreatureCard("Goblin Warrior", 2, "Common", 3, 2)

    print("CreatureCard Info:")
    info = dragon.get_card_info()
    print(info)

    print("\nPlaying Fire Dragon with 6 mana available:")
    game_state = {"mana": 6}

    playable = dragon.is_playable(6)
    print(f"Playable: {playable}")

    if playable:
        print(f"Play result: {dragon.play(game_state)}")

        print("\nFire Dragon attacks Goblin Warrior:")
        print(f"Attack result: {dragon.attack_target(goblin)}")

    print("\nTesting insufficient mana (3 available):")
    playable = dragon.is_playable(3)
    print(f"Playable: {playable}")

    print("\nAbstract pattern successfully demonstrated!")