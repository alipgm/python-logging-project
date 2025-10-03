import logging.config
import os

def setup_logging_from_file():
    """
    Assignment 10: Configure logging using external configuration file
    """
    # Create configuration file if it doesn't exist
    config_content = """
[loggers]
keys=root

[handlers]
keys=fileHandler,consoleHandler

[formatters]
keys=defaultFormatter,detailedFormatter

[logger_root]
level=DEBUG
handlers=fileHandler,consoleHandler

[handler_fileHandler]
class=FileHandler
level=DEBUG
formatter=detailedFormatter
args=('logs/advanced_logging_app.log', 'a')

[handler_consoleHandler]
class=StreamHandler
level=INFO
formatter=defaultFormatter
args=(sys.stdout,)

[formatter_defaultFormatter]
format=%(asctime)s - %(levelname)-8s - %(message)s
datefmt=%Y-%m-%d %H:%M:%S

[formatter_detailedFormatter]
format=%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s
datefmt=%Y-%m-%d %H:%M:%S
"""
    
    config_file = 'configs/logging.conf'
    os.makedirs('configs', exist_ok=True)
    
    with open(config_file, 'w') as f:
        f.write(config_content)
    
    # Configure logging from file
    logging.config.fileConfig(config_file)
    
    # Test the configuration
    logger = logging.getLogger(__name__)
    logger.debug('Debug message from file config')
    logger.info('Info message from file config')
    logger.warning('Warning message from file config')
    logger.error('Error message from file config')
    
    print(f"Advanced configuration completed using {config_file}")

if __name__ == "__main__":
    setup_logging_from_file()