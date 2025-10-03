"""
Example of using logging in a CLI application
"""

import logging
import argparse
from src.assignments.dict_config import configure_logging_with_dict

# Configure logging
configure_logging_with_dict()
logger = logging.getLogger(__name__)

def main():
    """Main CLI application function"""
    parser = argparse.ArgumentParser(description="Sample CLI application with logging")
    parser.add_argument("file", help="Input file to process")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    logger.info(f"Starting CLI application with file: {args.file}")
    
    try:
        # Simulate file processing
        logger.debug(f"Opening file: {args.file}")
        
        with open(args.file, 'r') as f:
            content = f.read()
        
        logger.info(f"Processed file with {len(content)} characters")
        
        if args.verbose:
            logger.debug(f"File content preview: {content[:100]}...")
        
        print(f"Successfully processed {args.file}")
        logger.info("CLI application completed successfully")
        
    except FileNotFoundError:
        logger.error(f"File not found: {args.file}")
        print(f"Error: File {args.file} not found")
        
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        print(f"Error: {e}")

if __name__ == "__main__":
    main()