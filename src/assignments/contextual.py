import logging

def logger_with_context():
    """
    Assignment 6: Contextual Logging
    Include contextual information in log messages
    """
    logger = logging.getLogger('context_logger')
    logger.setLevel(logging.DEBUG)
    
    file_handler = logging.FileHandler('logs/context_app.log')
    
    # Formatter with contextual info
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
    )
    file_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    
    def process_data(data):
        logger.info(f"Processing data: {data}")
        # Simulate some processing
        if len(data) > 5:
            logger.warning("Data length is large")
        return len(data)
    
    # Test the function
    process_data("test")
    process_data("very long data string")

def logger_with_additional_context(user_id, session_id):
    """
    Include additional contextual information
    """
    logger = logging.getLogger('additional_context_logger')
    logger.setLevel(logging.DEBUG)
    
    file_handler = logging.FileHandler('logs/additional_context_app.log')
    
    # Formatter with extra context
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - User:%(user_id)s - Session:%(session_id)s - %(message)s'
    )
    file_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    
    # Create extra context
    extra = {'user_id': user_id, 'session_id': session_id}
    
    logger.info('User login successful', extra=extra)
    logger.warning('Unusual activity detected', extra=extra)
    logger.error('Processing failed', extra=extra)

if __name__ == "__main__":
    logger_with_context()
    logger_with_additional_context('user123', 'session456')