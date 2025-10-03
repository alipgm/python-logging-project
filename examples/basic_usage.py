import logging
import os

def basic_logger():
    """
    Assignment 1: Basic Logging
    Create a basic logger that logs messages to a file named app.log
    """
    # Ensure logs directory exists
    os.makedirs('logs', exist_ok=True)
    
    # Configure basic logging
    logging.basicConfig(
        filename='logs/app.log', 
        level=logging.DEBUG,
        format='%(asctime)s - %(levelname)s - %(message)s',
        force=True  # Override any existing config
    )
    
    # Also add console handler to see output
    console = logging.StreamHandler()
    console.setLevel(logging.INFO)
    formatter = logging.Formatter('%(levelname)-8s - %(message)s')
    console.setFormatter(formatter)
    logging.getLogger('').addHandler(console)
    
    print("📝 Logging messages at different levels:")
    
    # Log messages of different levels
    logging.debug('This is a debug message')
    logging.info('This is an info message')
    logging.warning('This is a warning message')
    logging.error('This is an error message')
    logging.critical('This is a critical message')
    
    print("✅ Basic logging completed. Check logs/app.log")

if __name__ == "__main__":
    basic_logger()