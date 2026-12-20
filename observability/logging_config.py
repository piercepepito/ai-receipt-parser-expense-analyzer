import logging

import config

def logging_config():
    """
    Initialize logging and add basic configuration
    """
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=config.logging_level
    )