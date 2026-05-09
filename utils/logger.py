import logging

def setup_logger(name):
    logger = logging.getLogger(name)
    # Handlers and formatters are configured in config.py basicConfig
    # This function primarily serves to get a named logger instance
    return logger
