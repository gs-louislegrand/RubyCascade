# test_rubycascade.py
"""
Tests for RubyCascade module.
"""

import unittest
from rubycascade import RubyCascade

class TestRubyCascade(unittest.TestCase):
    """Test cases for RubyCascade class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = RubyCascade()
        self.assertIsInstance(instance, RubyCascade)
        
    def test_run_method(self):
        """Test the run method."""
        instance = RubyCascade()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
