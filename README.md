# proper-scoring-rules-engine
Assessing subjective probability coherence and predictive efficiency in sports betting via Quadratic and Logarithmic Scoring Rules.
# Rigorous Evaluation of Betting Odds Coherence via Strictly Proper Scoring Rules

## Abstract
This project investigates the predictive efficiency of professional bookmakers through the lens of **subjective probability theory** and **coherent betting frameworks**. Leveraging the foundations of the Dutch Book Theorem (de Finetti, 1937), we develop a multi-language software suite (Python/MATLAB) to normalize implied probabilities and evaluate them using **Strictly Proper Scoring Rules** (SPSRs).

## Theoretical Framework

### 1. Coherence and the Dutch Book Theorem
Following the formalization in *Sanfilippo (2025)*, a set of betting odds is considered **coherent** if and only if no betting strategy (Dutch Book) guarantees a profit or a loss regardless of the outcome. 

Let $H_1, H_2, H_3$ be a partition of the sample space (Home, Draw, Away). Given the bookmaker's quotes $Q = \{q_1, q_2, q_3\}$, the raw implied probabilities are $p_i = 1/q_i$. In practice, $\sum p_i > 1$ (the *overround*). To restore coherence, we apply a normalization mapping:
$$P(H_i) = \frac{1/q_i}{\sum_{j=1}^3 1/q_j}$$
This ensures that $\sum P(H_i) = 1$, satisfying the fundamental axiom of probability.

### 2. Evaluative Metrics (SPSRs)
To measure the "closeness" of the coherent distribution $P$ to the empirical realization $O$ (where $o_k = 1$ if outcome $k$ occurs, 0 otherwise), we utilize two SPSRs:

* **Quadratic Score (Brier Score):** Measures the L2-norm of the error vector.
    $$BS(P, O) = \sum_{k=1}^3 (P(H_k) - o_k)^2$$
* **Logarithmic Score:** Rooted in Information Theory, it measures the "surprise" of the outcome.
    $$LS(P, O) = \ln(P(H_{winning}))$$

## Software Architecture
The repository is structured to demonstrate **Software Engineering** excellence:
- **Modular Design:** Separation of concerns between data ingestion, mathematical modeling, and visualization.
- **Polyglot Implementation:** Parity between Python (OOP) and MATLAB (Functional) to ensure research reproducibility.
- **Unit Testing:** Automated verification of scoring axioms.

---

## Technical Specifications

### Python Environment
- **Core:** `pandas`, `numpy` for vectorized linear algebra.
- **Visualization:** `matplotlib` for asymptotic convergence analysis.

### MATLAB Environment
- Optimized for matrix operations and high-precision scientific plotting.