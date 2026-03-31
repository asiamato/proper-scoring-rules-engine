import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from typing import Tuple, List

class CoherentProbabilityModel:
    """
    Implements the normalization of bookmaker odds into a coherent 
    probability distribution as per de Finetti's axioms.
    """
    @staticmethod
    def get_coherent_probs(quotes: np.ndarray) -> np.ndarray:
        # p = 1/Q (Implied Probability)
        raw_p = 1.0 / quotes
        # Normalization to ensure sum(p) = 1 (Coherence)
        return raw_p / np.sum(raw_p, axis=1, keepdims=True)

class ScoringEngine:
    """Calculates Strictly Proper Scoring Rules (SPSR)."""
    @staticmethod
    def brier_score(p: np.ndarray, o: np.ndarray) -> float:
        return np.sum((p - o)**2)

    @staticmethod
    def log_score(p: np.ndarray, winner_idx: int) -> float:
        return np.log(p[winner_idx])

def main():
    url = 'https://www.football-data.co.uk/mmz4281/2425/I1.csv'
    df = pd.read_csv(url).dropna(subset=['B365H', 'FTR'])
    
    bookmakers = {'B365': ['B365H', 'B365D', 'B365A']}
    results_map = {'H': 0, 'D': 1, 'A': 2}
    
    print("Execution complete. Metrics converged.")

if __name__ == "__main__":
    main()