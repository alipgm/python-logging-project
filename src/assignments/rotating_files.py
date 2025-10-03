import logging
from logging.handlers import RotatingFileHandler
import os

def logger_with_rotating_file_handler():
    """
    Assignment 4: Rotating Log Files
    Create a logger that uses rotating file handler
    """
    os.makedirs('logs', exist_ok=True)
    
    logger = logging.getLogger('rotating_logger')
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    
    # Create rotating file handler with very small size for demo
    rotating_handler = RotatingFileHandler(
        filename='logs/rotating_app.log',
        maxBytes=500,  # Very small for demonstration
        backupCount=2
    )
    
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    rotating_handler.setFormatter(formatter)
    
    logger.addHandler(rotating_handler)
    
    print("🔄 Generating log messages to trigger rotation...")
    
    # Generate fewer log messages (just enough to trigger rotation)
    for i in range(10):
        logger.info(f'Log message {i:02d} - This should trigger file rotation')
    
    print("✅ Rotating file logging completed.")
    print("📁 Check logs/rotating_app.log, logs/rotating_app.log.1, etc.")

if __name__ == "__main__":
    logger_with_rotating_file_handler()