# test_vectorhub.py
"""
Tests for VectorHub module.
"""

import unittest
from vectorhub import VectorHub

class TestVectorHub(unittest.TestCase):
    """Test cases for VectorHub class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = VectorHub()
        self.assertIsInstance(instance, VectorHub)
        
    def test_run_method(self):
        """Test the run method."""
        instance = VectorHub()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
