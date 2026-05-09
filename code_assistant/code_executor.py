import subprocess
import logging
import os
import tempfile

logger = logging.getLogger(__name__)

def execute_python_code(code_string):
    """Executes Python code safely in a subprocess and returns its output or error."""
    # Create a temporary file to write the code into
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.py') as temp_file:
        temp_file.write(code_string)
        temp_file_path = temp_file.name

    try:
        logger.info(f"Executing Python code from: {temp_file_path}")
        # Use python3 to execute the script
        result = subprocess.run(['python3', temp_file_path], capture_output=True, text=True, check=True, timeout=30)
        logger.info(f"Code execution successful. Output:\n{result.stdout}")
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        logger.error(f"Python code execution failed. Stderr:\n{e.stderr}\nStdout:\n{e.stdout}")
        return f"Execution failed:\n{e.stderr}\n{e.stdout}"
    except subprocess.TimeoutExpired:
        logger.error("Python code execution timed out.")
        return "Execution timed out: The code took too long to run."
    except Exception as e:
        logger.error(f"An unexpected error occurred during code execution: {e}")
        return f"An unexpected error occurred: {e}"
    finally:
        # Clean up the temporary file
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
