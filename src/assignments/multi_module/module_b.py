import logging
import statistics

logger = logging.getLogger(__name__)

def calculate_stats(numbers):
    """
    Calculate statistics for a list of numbers
    """
    logger.info(f'Module B: Calculating stats for {len(numbers)} numbers')
    
    try:
        if len(numbers) < 2:
            logger.warning('Module B: Insufficient data for statistics')
            return None
        
        mean = statistics.mean(numbers)
        median = statistics.median(numbers)
        
        logger.debug(f'Module B: Mean: {mean}, Median: {median}')
        logger.info('Module B: Statistics calculation completed')
        
        return {'mean': mean, 'median': median}
        
    except Exception as e:
        logger.error(f'Module B: Error calculating statistics: {e}', exc_info=True)
        raise