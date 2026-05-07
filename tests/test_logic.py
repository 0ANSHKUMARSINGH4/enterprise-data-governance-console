import unittest
import pandas as pd
import numpy as np
import sys
import os

# Add src to path for testing
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from engine.cleaner import clean_data

class TestDataLogic(unittest.TestCase):
    def setUp(self):
        self.test_df = pd.DataFrame({
            "Name": [" John ", "Alice", "John "],
            "Age": [25, np.nan, 25],
            "ID": [1, 2, 1]
        })

    def test_cleaning_deduplication(self):
        cleaned = clean_data(self.test_df)
        # John at index 0 and 2 are same after stripping
        self.assertEqual(len(cleaned), 2)

    def test_cleaning_null_handling(self):
        cleaned = clean_data(self.test_df, fill_numeric=0)
        self.assertEqual(cleaned['Age'].isnull().sum(), 0)
        self.assertEqual(cleaned['Age'].iloc[1], 0)

if __name__ == "__main__":
    unittest.main()
