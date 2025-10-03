import unittest
import os
import logging
from src.assignments.basic_logging import basic_logger

class TestBasicLogging(unittest.TestCase):
    
    def setUp(self):
        """Setup before each test"""
        self.log_file = 'logs/app.log'
        
    def test_basic_logger_creates_file(self):
        """Test that basic_logger creates log file"""
        # Remove existing log file
        if os.path.exists(self.log_file):
            os.remove(self.log_file)
        
        # Run the function
        basic_logger()
        
        # Check if log file was created
        self.assertTrue(os.path.exists(self.log_file))
        
        # Check if file has content
        with open(self.log_file, 'r') as f:
            content = f.read()
            self.assertGreater(len(content), 0)
            self.assertIn('DEBUG', content)
            self.assertIn('INFO', content)
            self.assertIn('WARNING', content)

if __name__ == '__main__':
    unittest.main()