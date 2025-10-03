import logging

logger = logging.getLogger(__name__)

def process_data(data):
    """
    Process data and log activities
    """
    logger.info(f'Module A: Starting to process data: {data}')
    
    try:
        # Simulate data processing
        if not data:
            logger.warning('Module A: Empty data received')
            return None
        
        result = len(data)
        logger.debug(f'Module A: Data length calculated: {result}')
        logger.info('Module A: Data processing completed successfully')
        
        return result
        
    except Exception as e:
        logger.error(f'Module A: Error processing data: {e}', exc_info=True)
        raise