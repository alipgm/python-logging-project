import logging.config

def configure_logging_with_dict():
    """
    Assignment 7: Configuring Logging with Dictionary
    Configure logging using a dictionary configuration
    """
    log_config = {
        'version': 1,
        'disable_existing_loggers': False,
        
        'formatters': {
            'standard': {
                'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            },
            'detailed': {
                'format': '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
            }
        },
        
        'handlers': {
            'file': {
                'class': 'logging.FileHandler',
                'filename': 'logs/dict_config_app.log',
                'level': 'DEBUG',
                'formatter': 'detailed'
            },
            'console': {
                'class': 'logging.StreamHandler',
                'level': 'INFO',
                'formatter': 'standard'
            }
        },
        
        'loggers': {
            '': {  # root logger
                'handlers': ['file', 'console'],
                'level': 'DEBUG',
                'propagate': True
            },
            'special': {
                'handlers': ['file'],
                'level': 'WARNING',
                'propagate': False
            }
        }
    }
    
    # Apply configuration
    logging.config.dictConfig(log_config)
    
    # Test logging
    logger = logging.getLogger(__name__)
    logger.debug('Debug message from dict config')
    logger.info('Info message from dict config')
    logger.warning('Warning message from dict config')
    
    special_logger = logging.getLogger('special')
    special_logger.warning('Special warning message')
    special_logger.info('This info message should not appear in console')

if __name__ == "__main__":
    configure_logging_with_dict()