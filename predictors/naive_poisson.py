import math
import pandas as pd
from predictors.base import BasePredictor

class NaivePoissonPredictor(BasePredictor):
    def __init__(self):
        self.team_stats = {}
        self.league_avg_goals = 1.0
        self.prior_scored = 1.0
        self.prior_conceded = 1.0

    def fit(self, matches_df: pd.DataFrame) -> None:
        if matches_df.empty:
            return
        all_goals_scored = matches_df["home_goals"].sum() + matches_df["away_goals"].sum()
        self.league_avg_goals = all_goals_scored/(len(matches_df)*2)
        self.prior_scored = self.league_avg_goals
        self.prior_conceded = self.league_avg_goals
        
        teams = pd.concat([matches_df['home_team'], matches_df['away_team']]).unique()
        for team in teams:
            scored = matches_df[matches_df['home_team'] == team]["home_goals"].sum() + matches_df[matches_df['away_team'] == team]["away_goals"].sum()
            conceded = matches_df[matches_df['home_team'] == team]["away_goals"].sum() + matches_df[matches_df['away_team'] == team]["home_goals"].sum()
            
            games_played = len(matches_df[matches_df['home_team'] == team]) + len(matches_df[matches_df['away_team'] == team])

            if games_played>0:
                self.team_stats[team] = {
                    'scored_avg' : scored/games_played,
                    'conceded_avg' : conceded/games_played,
                }


    def _poisson_prob(self, lam: float, k: int) -> float:
        return math.exp(-lam) * (lam ** k) / math.factorial(k)

    def predict(self, home: str, away: str) -> dict:
        default_stats = {'scored_avg': self.prior_scored, 'conceded_avg': self.prior_conceded}
        home_stats = self.team_stats.get(home,default_stats)
        away_stats = self.team_stats.get(away,default_stats)
        
        lam_home = (home_stats['scored_avg'] * away_stats['conceded_avg']) / self.league_avg_goals
        lam_away = (away_stats['scored_avg'] * home_stats['conceded_avg']) / self.league_avg_goals
        
        p_home, p_draw, p_away = 0.0, 0.0, 0.0
        max_goals = 10
        
        for h in range(max_goals + 1):
            for a in range(max_goals + 1):
                prob = self._poisson_prob(lam_home, h) * self._poisson_prob(lam_away, a)
                if h > a:
                    p_home += prob
                elif h == a:
                    p_draw += prob
                else:
                    p_away += prob
                    
        total = p_home + p_draw + p_away
        return {
            'p_home': p_home / total,
            'p_draw': p_draw / total,
            'p_away': p_away / total
        }