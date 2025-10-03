import logging
import logging.config
from . import module_a, module_b

def setup_logging():
    """
    Setup logging for multi-module application
    """
    log_config = {
        'version': 1,
        'formatters': {
            'default': {
                'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            }
        },
        'handlers': {
            'file': {
                'class': 'logging.FileHandler',
                'filename': 'logs/multi_module_app.log',
                'formatter': 'default',
                'level': 'DEBUG'
            },
            'console': {
                'class': 'logging.StreamHandler',
                'formatter': 'default',
                'level': 'INFO'
            }
        },
        'root': {
            'handlers': ['file', 'console'],
            'level': 'DEBUG'
        }
    }
    logging.config.dictConfig(log_config)

def main():
    """
    Main function for multi-module application
    """
    setup_logging()
    logger = logging.getLogger(__name__)
    
    logger.info('Main module started')
    
    # Call functions from other modules
    module_a.process_data("sample data")
    module_b.calculate_stats([1, 2, 3, 4, 5])
    
    logger.info('Main module finished')

if __name__ == '__main__':
    main()