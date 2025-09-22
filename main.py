from texas_holdem.game import TexasHoldem
from texas_holdem.player import Player

if __name__ == "__main__":
    players = [Player("Alice"), Player("Bob")]
    game = TexasHoldem(players)

    game.deal_hole_cards()
    print("\n--- Hole Cards ---")
    for p in players:
        print(f"{p.name}: {p.hand}")

    game.deal_flop()
    print("\n--- Flop ---")
    print("Community:", game.community)

    game.deal_turn()
    print("\n--- Turn ---")
    print("Community:", game.community)

    game.deal_river()
    print("\n--- River ---")
    print("Community:", game.community)

    print("\n--- Show Results ---")
    game.showdown()
