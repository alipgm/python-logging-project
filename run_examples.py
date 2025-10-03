#!/usr/bin/env python3
"""
Script to run all logging examples and assignments
"""

import sys
import os
import logging

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

def setup_console_logging():
    """Setup basic console logging for all assignments"""
    # Clear any existing handlers
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)
    
    # Setup basic console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(message)s')
    console_handler.setFormatter(formatter)
    
    logging.basicConfig(
        level=logging.DEBUG,
        handlers=[console_handler],
        force=True
    )

def main():
    print("🚀 Running Python Logging Project Examples")
    print("=" * 50)
    
    # Setup console logging first
    setup_console_logging()
    
    try:
        # Assignment 1: Basic Logging
        print("\n📝 Assignment 1: Basic Logging")
        from src.assignments.basic_logging import basic_logger
        basic_logger()
        print("✅ Completed - Check logs/app.log file")
        
        # Assignment 2: Handlers
        print("\n📝 Assignment 2: Handlers")
        from src.assignments.handlers import logger_with_handlers
        logger_with_handlers()
        print("✅ Completed - Check console and logs/app.log")
        
        # Assignment 3: Formatting
        print("\n📝 Assignment 3: Formatting")
        from src.assignments.formatting import logger_with_custom_format, logger_with_different_formats
        logger_with_custom_format()
        logger_with_different_formats()
        print("✅ Completed - Check logs/custom_app.log and logs/multi_format_app.log")
        
        # Assignment 4: Rotating Files
        print("\n📝 Assignment 4: Rotating Files")
        from src.assignments.rotating_files import logger_with_rotating_file_handler
        logger_with_rotating_file_handler()
        print("✅ Completed - Check logs/rotating_app.log files")
        
        # Assignment 5: Exceptions
        print("\n📝 Assignment 5: Exceptions")
        from src.assignments.exceptions import log_exception
        log_exception()
        print("✅ Completed - Check logs/exception_app.log")
        
        # Assignment 6: Contextual Logging
        print("\n📝 Assignment 6: Contextual Logging")
        from src.assignments.contextual import logger_with_context, logger_with_additional_context
        logger_with_context()
        logger_with_additional_context('user123', 'session456')
        print("✅ Completed - Check logs/context_app.log and logs/additional_context_app.log")
        
        # Assignment 7: Dictionary Config
        print("\n📝 Assignment 7: Dictionary Config")
        from src.assignments.dict_config import configure_logging_with_dict
        configure_logging_with_dict()
        print("✅ Completed - Check logs/dict_config_app.log")
        
        # Assignment 8: Multi-module Application
        print("\n📝 Assignment 8: Multi-module Application")
        from src.assignments.multi_module.main import main as multi_module_main
        multi_module_main()
        print("✅ Completed - Check logs/multi_module_app.log")
        
        # Assignment 9: Performance
        print("\n📝 Assignment 9: Performance")
        from src.assignments.performance import benchmark_logging_performance, benchmark_logging_formatting_performance
        benchmark_logging_performance()
        benchmark_logging_formatting_performance()
        print("✅ Completed - Performance results shown above")
        
        # Assignment 10: Advanced Config
        print("\n📝 Assignment 10: Advanced Config")
        from src.assignments.advanced_config import setup_logging_from_file
        setup_logging_from_file()
        print("✅ Completed - Check logs/advanced_logging_app.log")
        
        print("\n🎉 All assignments completed successfully!")
        print("📁 Check the 'logs' directory for generated log files")
        
        # Show log files created
        print("\n📋 Generated log files:")
        log_files = [f for f in os.listdir('logs') if f.endswith('.log')]
        for log_file in sorted(log_files):
            file_path = os.path.join('logs', log_file)
            file_size = os.path.getsize(file_path)
            print(f"  - {log_file} ({file_size} bytes)")
        
    except Exception as e:
        print(f"❌ Error running examples: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()