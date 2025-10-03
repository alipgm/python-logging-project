### src/utils/config_loader.py
"""
Utility functions for loading logging configurations
"""

import logging.config
import json
import yaml

def load_config_from_json(config_file):
    """Load logging configuration from JSON file"""
    with open(config_file, 'r') as f:
        config = json.load(f)
    logging.config.dictConfig(config)

def load_config_from_yaml(config_file):
    """Load logging configuration from YAML file"""
    try:
        import yaml
        with open(config_file, 'r') as f:
            config = yaml.safe_load(f)
        logging.config.dictConfig(config)
    except ImportError:
        raise ImportError("PyYAML is required for YAML configuration")