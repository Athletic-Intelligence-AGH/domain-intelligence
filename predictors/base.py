import pandas as pd
from abc import ABC, abstractmethod

class BasePredictor(ABC):
    @abstractmethod
    def fit(self, matches_df: pd.DataFrame) -> None:
        """Trenuj model na historycznych danych."""
        pass

    @abstractmethod
    def predict(self, home: str, away: str) -> dict:
        """
        Zwróć prawdopodobieństwa wyniku meczu.
        Musi zwracać: {'p_home': float, 'p_draw': float, 'p_away': float}
        Gdzie p_home + p_draw + p_away == 1.0
        """
        pass