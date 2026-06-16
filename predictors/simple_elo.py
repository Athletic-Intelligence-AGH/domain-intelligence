import pandas as pd
from .base import BasePredictor

class SimpleEloPredictor(BasePredictor):
    def __init__(self, k_factor: int = 20, initial_elo: float = 1500.0):
        self.ratings = {}
        self.k_factor = k_factor
        self.initial_elo = initial_elo

    def _get_rating(self, team: str) -> float:
        """Zwraca wartość rankingu elo"""
        return self.ratings.get(team, self.initial_elo)

    def _expected_score(self, rating_a: float, rating_b: float) -> float:
        """Zwraca P(A wins)"""
        return 1 / (1 + 10 ** ((rating_b - rating_a) / 400))

    def fit(self, matches_df: pd.DataFrame) -> None:
        if matches_df.empty:
            return
            
        for _, row in matches_df.iterrows():
            home, away = row['home_team'], row['away_team']
            home_goals, away_goals = row['home_goals'], row['away_goals']
            
            r_home = self._get_rating(home)
            r_away = self._get_rating(away)
            
            e_home = self._expected_score(r_home, r_away)
            e_away = self._expected_score(r_away, r_home)
            
            if home_goals > away_goals:
                s_home, s_away = 1.0, 0.0
            elif home_goals < away_goals:
                s_home, s_away = 0.0, 1.0
            else:
                s_home, s_away = 0.5, 0.5
                
            self.ratings[home] = r_home + self.k_factor * (s_home - e_home)
            self.ratings[away] = r_away + self.k_factor * (s_away - e_away)

    def predict(self, home: str, away: str) -> dict:
        r_home = self._get_rating(home)
        r_away = self._get_rating(away)
        
        e_home = self._expected_score(r_home, r_away)
        e_away = self._expected_score(r_away, r_home)
        
        if abs(e_home - e_away) < 0.15:
            p_draw = 0.25
        else:
            p_draw = 0.20
            
        remaining_p = 1.0 - p_draw
        p_home = e_home * remaining_p
        p_away = e_away * remaining_p
        
        return {
            'p_home': p_home,
            'p_draw': p_draw,
            'p_away': p_away
        }