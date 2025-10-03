import logging
import os

def logger_with_custom_format():
    """
    Assignment 3: Custom Formatting
    Create a logger with custom log message format
    """
    os.makedirs('logs', exist_ok=True)
    
    logger = logging.getLogger('custom_format_logger')
    logger.setLevel(logging.DEBUG)
    
    # File handler with custom format
    file_handler = logging.FileHandler('logs/custom_app.log')
    console_handler = logging.StreamHandler()
    
    # Custom formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)-8s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    print("📝 Testing custom formatting:")
    
    logger.debug('Debug message with custom format')
    logger.info('Info message with custom format')
    logger.warning('Warning message with custom format')

def logger_with_different_formats():
    """
    Different formats for file and console handlers
    """
    logger = logging.getLogger('multi_format_logger')
    logger.setLevel(logging.DEBUG)
    
    # File handler with detailed format
    file_handler = logging.FileHandler('logs/multi_format_app.log')
    file_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
    )
    file_handler.setFormatter(file_formatter)
    
    # Console handler with simple format
    console_handler = logging.StreamHandler()
    console_formatter = logging.Formatter('%(levelname)-8s - %(message)s')
    console_handler.setFormatter(console_formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    print("📝 Testing different formats for file vs console:")
    
    logger.debug('Message with different formats')
    logger.info('Info message with different formats')

if __name__ == "__main__":
    logger_with_custom_format()
    logger_with_different_formats()