import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# Ollama Model Definitions
MAIN_REASONING_MODEL = "llama3"
FAST_RESPONSE_MODEL = "llama3"
CODING_MODEL = "deepseek-coder:6.7b"
