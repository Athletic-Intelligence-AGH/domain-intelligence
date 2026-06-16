import pandas as pd
from predictors.base import BasePredictor

class HomeBiasPredictor(BasePredictor):
    def __init__(self):
        self.p_home = 0.34
        self.p_draw = 0.33
        self.p_away = 0.33

    def fit(self, matches_df: pd.DataFrame) -> None:
        if matches_df.empty:
            return
            
        total_matches = len(matches_df)
        home_wins = sum(matches_df['home_goals'] > matches_df['away_goals'])
        draws = sum(matches_df['home_goals'] == matches_df['away_goals'])
        away_wins = sum(matches_df['home_goals'] < matches_df['away_goals'])

        self.p_home = home_wins / total_matches
        self.p_draw = draws / total_matches
        self.p_away = away_wins / total_matches

    def predict(self, home: str, away: str) -> dict:
        return {
            'p_home': self.p_home,
            'p_draw': self.p_draw,
            'p_away': self.p_away
        }