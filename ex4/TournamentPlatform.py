from ex4.TournamentCard import TournamentCard

class TournamentPlatform():
    def __init__(self):
        self.cards = {}
        self.leaderboard = []
        self.match_played = 0
    def register_card(self, card: TournamentCard)-> str:
        self.cards[card.id] = card
        return card.id

    def create_match(self, card1_id: str, card2_id: str)-> dict:
        self.match_played+=1
        player1 = self.cards[card1_id]
        player2 = self.cards[card2_id]
        if player1.attack_power > player2.attack_power:
            winer = player1
            loser = player2
        else:
            winer = player2
            loser = player1
        
        winer.update_wins(1)
        loser.update_losses(1)
        
        return {
            'winner': winer.id, 'loser': loser.id,
             'winner_rating': winer.calculate_rating(), 'loser_rating': loser.calculate_rating()
        }

    def get_leaderboard(self) -> list:
        players = self.cards.copy()
        
        while players:
            tmp_player = next(iter(players.values()))
            for key, value in players.items():
                if value.base_rating >= tmp_player.base_rating:
                    tmp_player = value
                    players.pop(key)
                    break
            self.leaderboard.append(tmp_player)
        
        counter = 1
        for item in self.leaderboard:
            print(f"{counter}. {item.name} -  Rating: {item.base_rating} ({item.wins}-{item.losses})")
            counter += 1
        
        
            

    def generate_tournament_report(self)-> dict:
        avg_rating = 0
        sum = 0
        for key, value in self.cards.items():
            sum = sum + value.base_rating
        if len(self.cards) is not 0:
            avg_rating = sum / len(self.leaderboard)  
        return {
            'total_cards': len(self.cards), 'matches_played': self.match_played,
            'avg_rating': int(avg_rating), 'platform_status': 'active'}