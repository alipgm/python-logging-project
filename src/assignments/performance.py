import logging
import time
from logging.handlers import RotatingFileHandler
import os

def benchmark_logging_performance():
    """
    Assignment 9: Benchmark logging performance with different handlers
    """
    iterations = 100
    
    print(f"📊 Performance Benchmark ({iterations} iterations)")
    print("=" * 50)
    
    # Suppress console output during benchmarks
    original_handlers = logging.root.handlers[:]
    
    # File Handler
    logger = logging.getLogger('file_performance')
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    
    file_handler = logging.FileHandler('logs/performance_file.log')
    logger.addHandler(file_handler)
    
    start_time = time.time()
    for i in range(iterations):
        logger.debug(f'Performance test message {i}')
    file_time = time.time() - start_time
    logger.removeHandler(file_handler)
    
    # Console Handler (suppress output)
    import io
    from contextlib import redirect_stdout, redirect_stderr
    
    f = io.StringIO()
    with redirect_stdout(f), redirect_stderr(f):
        console_handler = logging.StreamHandler()
        logger.addHandler(console_handler)
        
        start_time = time.time()
        for i in range(iterations):
            logger.debug(f'Performance test message {i}')
        console_time = time.time() - start_time
        logger.removeHandler(console_handler)
    
    # Rotating File Handler
    rotating_handler = RotatingFileHandler(
        'logs/performance_rotating.log', 
        maxBytes=2000, 
        backupCount=3
    )
    logger.addHandler(rotating_handler)
    
    start_time = time.time()
    for i in range(iterations):
        logger.debug(f'Performance test message {i}')
    rotating_time = time.time() - start_time
    logger.removeHandler(rotating_handler)
    
    # Restore original handlers
    logging.root.handlers = original_handlers
    
    print(f"📁 File Handler:      {file_time:.4f} seconds 🏆")
    print(f"🖥️  Console Handler:   {console_time:.4f} seconds ⚠️")
    print(f"🔄 Rotating Handler:  {rotating_time:.4f} seconds")
    print(f"\n💡 Note: Console Handler is slower because terminal I/O is expensive")

def benchmark_logging_formatting_performance():
    """
    Compare performance with and without formatting
    """
    iterations = 100
    
    print(f"\n🎨 Formatting Performance Benchmark ({iterations} iterations)")
    print("=" * 50)
    
    logger = logging.getLogger('formatting_performance')
    logger.setLevel(logging.DEBUG)
    logger.propagate = False
    
    # Without formatting (simple)
    file_handler = logging.FileHandler('logs/performance_no_format.log')
    logger.addHandler(file_handler)
    
    start_time = time.time()
    for i in range(iterations):
        logger.debug(f'Simple message {i}')
    no_format_time = time.time() - start_time
    logger.removeHandler(file_handler)
    
    # With complex formatting
    file_handler = logging.FileHandler('logs/performance_with_format.log')
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
    )
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    start_time = time.time()
    for i in range(iterations):
        logger.debug(f'Complex formatted message {i}')
    with_format_time = time.time() - start_time
    logger.removeHandler(file_handler)
    
    print(f"📝 Without Formatting: {no_format_time:.4f} seconds 🏆")
    print(f"🎨 With Formatting:    {with_format_time:.4f} seconds")
    print(f"📊 Difference:         {with_format_time - no_format_time:.4f} seconds")
    
    percentage_increase = ((with_format_time - no_format_time) / no_format_time) * 100
    print(f"📈 Performance Impact: {percentage_increase:.1f}% slower with formatting")

if __name__ == "__main__":
    benchmark_logging_performance()
    benchmark_logging_formatting_performance()