import logging
import os

def logger_with_handlers():
    """
    Assignment 2: Logging with Different Handlers
    Create a logger that logs to both file and console with different levels
    """
    # Ensure logs directory exists
    os.makedirs('logs', exist_ok=True)
    
    # Create a dedicated logger (not root)
    logger = logging.getLogger('handlers_assignment')
    logger.setLevel(logging.DEBUG)
    logger.propagate = False  # Prevent propagation to root logger
    
    # File handler - DEBUG level
    file_handler = logging.FileHandler('logs/app_handlers.log')
    file_handler.setLevel(logging.DEBUG)
    
    # Console handler - INFO level
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    
    # Create formatter
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    # Add handlers to logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    print("📝 Testing different handlers:")
    print("DEBUG messages → File only")
    print("INFO+ messages → File + Console")
    
    # Log messages
    logger.debug('This is a DEBUG message (file only)')
    logger.info('This is an INFO message (file and console)')
    logger.warning('This is a WARNING message (file and console)')
    logger.error('This is an ERROR message (file and console)')
    logger.critical('This is a CRITICAL message (file and console)')

if __name__ == "__main__":
    logger_with_handlers()