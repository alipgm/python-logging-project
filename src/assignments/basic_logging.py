import logging

def basic_logger():
    """
    Assignment 1: Basic Logging
    Create a basic logger that logs messages to a file named app.log
    """
    # Configure basic logging
    logging.basicConfig(
        filename='logs/app.log', 
        level=logging.DEBUG,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    # Log messages of different levels
    logging.debug('This is a debug message')
    logging.info('This is an info message')
    logging.warning('This is a warning message')
    logging.error('This is an error message')
    logging.critical('This is a critical message')
    
    print("Basic logging completed. Check logs/app.log")

if __name__ == "__main__":
    basic_logger()