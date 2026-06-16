import pandas as pd

def load_data(filepath: str = "data/external/POL.csv") -> pd.DataFrame:
    df = pd.read_csv(filepath)
    
    column_mapping = {
        'Season': 'season',
        'Home': 'home_team',
        'Away': 'away_team',
        'HG': 'home_goals',
        'AG': 'away_goals',
        'Date': 'date'
    }
    
    df = df.rename(columns=column_mapping)
    required_columns = ['season', 'date', 'home_team', 'away_team', 'home_goals', 'away_goals']
    existing_columns = [col for col in required_columns if col in df.columns]
    df = df[existing_columns].copy()
    
    df = df.dropna(subset=['home_team', 'away_team', 'home_goals', 'away_goals'])
    df['home_goals'] = df['home_goals'].astype(int)
    df['away_goals'] = df['away_goals'].astype(int)
    
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'], format='%d/%m/%Y', errors='coerce')
        df = df.sort_values(by='date').reset_index(drop=True)
    
    return df