import unittest
import numpy as np
from core import CoherentProbabilityModel

class TestProbabilityAxioms(unittest.TestCase):
    def test_coherence_sum_to_one(self):
        # Arbitrary non-coherent quotes (sum of 1/q > 1)
        quotes = np.array([[2.0, 3.0, 4.0]]) 
        coherent_p = CoherentProbabilityModel.get_coherent_probs(quotes)
        self.assertAlmostEqual(np.sum(coherent_p), 1.0, places=7)

if __name__ == '__main__':
    unittest.main()