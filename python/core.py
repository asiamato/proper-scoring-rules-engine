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
        raw_p = 1.0 / quotes
        return raw_p / np.sum(raw_p, axis=1, keepdims=True)

class ScoringEngine:
    """Calculates Strictly Proper Scoring Rules (SPSR)."""
    @staticmethod
    def brier_score(p: np.ndarray, o: np.ndarray) -> np.ndarray:
        # Calcola il Brier Score per ogni partita
        return np.sum((p - o)**2, axis=1)

    @staticmethod
    def log_score(p: np.ndarray, o: np.ndarray) -> np.ndarray:
        # Calcola il Log Score prendendo la probabilità dell'evento verificatosi
        winner_probs = np.sum(p * o, axis=1)
        return np.log(winner_probs)

def plot_asymptotic_convergence(brier_scores: np.ndarray, log_scores: np.ndarray, bookmakers: List[str]):
    """Renders the convergence plots for the evaluated metrics."""
    n_matches = brier_scores.shape[0]
    match_range = np.arange(1, n_matches + 1)
    
    # 1. Brier Score Plot
    plt.figure(figsize=(10, 6))
    for j, bm in enumerate(bookmakers):
        cum_brier = np.cumsum(brier_scores[:, j]) / match_range
        plt.plot(match_range, cum_brier, label=bm, linewidth=1.5)
    
    plt.title('Asymptotic Convergence of Mean Brier Score')
    plt.xlabel('Sample Size (Matches)')
    plt.ylabel('E[BS] (Lower is better)')
    plt.legend()
    plt.grid(True)
    plt.show()

    # 2. Log Score Plot
    plt.figure(figsize=(10, 6))
    for j, bm in enumerate(bookmakers):
        cum_log = np.cumsum(log_scores[:, j]) / match_range
        plt.plot(match_range, cum_log, label=bm, linewidth=1.5)
        
    plt.title('Asymptotic Convergence of Mean Logarithmic Score')
    plt.xlabel('Sample Size (Matches)')
    plt.ylabel('E[LS] (Closer to 0 is better)')
    plt.legend()
    plt.grid(True)
    plt.show()

def main():
    print("Fetching data and initializing the engine...")
    url = 'https://www.football-data.co.uk/mmz4281/2425/I1.csv'
    df = pd.read_csv(url).dropna(subset=['B365H', 'BWH', 'WHH', 'FTR'])
    
    bookmakers = ['B365', 'BW', 'WH']
    n_matches = len(df)
    
    brier_matrix = np.zeros((n_matches, len(bookmakers)))
    log_matrix = np.zeros((n_matches, len(bookmakers)))
    
    o_matrix = np.zeros((n_matches, 3))
    o_matrix[df['FTR'] == 'H', 0] = 1
    o_matrix[df['FTR'] == 'D', 1] = 1
    o_matrix[df['FTR'] == 'A', 2] = 1

    for j, bm in enumerate(bookmakers):
        quotes = df[[f'{bm}H', f'{bm}D', f'{bm}A']].values
        p_coherent = CoherentProbabilityModel.get_coherent_probs(quotes)
        brier_matrix[:, j] = ScoringEngine.brier_score(p_coherent, o_matrix)
        log_matrix[:, j] = ScoringEngine.log_score(p_coherent, o_matrix)

    print("Calculations complete. Rendering plots...")
    plot_asymptotic_convergence(brier_matrix, log_matrix, bookmakers)

if __name__ == "__main__":
    main()
