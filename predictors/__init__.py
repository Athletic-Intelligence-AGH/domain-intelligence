from .home_bias import HomeBiasPredictor
from .naive_poisson import NaivePoissonPredictor
from .simple_elo import SimpleEloPredictor

class DixonColesPredictor:
    pass

ALL_MODELS = {
    'home_bias': HomeBiasPredictor,
    'naive_poisson': NaivePoissonPredictor,
    'simple_elo': SimpleEloPredictor,
    'dixon_coles': DixonColesPredictor,
}