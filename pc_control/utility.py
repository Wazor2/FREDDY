import logging
import os
import re
import difflib
from pathlib import Path
from typing import Dict, List, Optional, Any, Set

# =============================================================================
# LOGGING SETUP
# =============================================================================

def setup_logger(name: str = "FreddyV2") -> logging.Logger:
    """Configures and returns a production-grade logger."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.DEBUG)
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger

logger = setup_logger()

# =============================================================================
# ALIAS AND NORMALIZATION MAPS
# =============================================================================

APP_ALIASES: Dict[str, List[str]] = {
    "chrome": ["google chrome", "browser", "web browser", "internet"],
    "edge": ["msedge", "microsoft edge"],
    "vscode": ["code", "visual studio code"],
    "paint": ["mspaint", "drawing"],
    "calculator": ["calc"],
    "cmd": ["command prompt", "terminal", "shell"],
    "powershell": ["pwsh"],
    "explorer": ["file explorer", "my computer", "this pc", "folder explorer"],
    "discord": ["dc"],
    "steam": ["gaming"],
    "telegram": ["tg"],
    "whatsapp": ["wa"],
    "spotify": ["music player", "songs"],
    "obs": ["obs studio", "recorder"],
    "blender": ["3d"],
    "armoury crate": ["asus", "rog"],
    "camera": ["webcam"],
    "notepad": ["text editor", "notes"]
}

SYSTEM_ALIASES: Dict[str, List[str]] = {
    "shutdown": ["turn off", "power off", "kill pc", "shutdown pc"],
    "restart": ["reboot", "refresh pc", "restart computer"],
    "sleep": ["hibernate", "standby"],
    "lock": ["sign out", "logout", "lock screen"],
    "freddy": ["yourself", "assistant", "bot", "freddy v2"]
}

# =============================================================================
# SAFETY SYSTEM
# =============================================================================

PROTECTED_PATHS: Set[str] = {
    "C:\\Windows",
    "C:\\Program Files",
    "C:\\Program Files (x86)",
    "C:\\Users\\Public",
    "C:\\Windows\\System32",
    os.getcwd() # Protect current project folder
}

def is_path_safe(path: str) -> bool:
    """Checks if a path is outside protected system zones."""
    try:
        abs_path = str(Path(path).resolve()).lower()
        for protected in PROTECTED_PATHS:
            if abs_path.startswith(protected.lower()):
                return False
        # Block root drives
        if re.match(r'^[a-z]:\\?$', abs_path):
            return False
        return True
    except Exception:
        return False

# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def normalize_text(text: str) -> str:
    """Normalizes input text for consistent parsing."""
    if not text:
        return ""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s]', '', text)
    return text

def find_best_match(word: str, possibilities: List[str], cutoff: float = 0.6) -> Optional[str]:
    """Uses difflib to find the closest match for typo correction."""
    matches = difflib.get_close_matches(word, possibilities, n=1, cutoff=cutoff)
    return matches[0] if matches else None

def resolve_app_name(raw_name: str) -> str:
    """Resolves a raw app name to a standardized key using aliases and typo correction."""
    normalized = normalize_text(raw_name)
    
    # 1. Direct match in keys
    if normalized in APP_ALIASES:
        return normalized
    
    # 2. Check aliases
    for standard_name, aliases in APP_ALIASES.items():
        if normalized in aliases:
            return standard_name
            
    # 3. Typo correction on keys
    match = find_best_match(normalized, list(APP_ALIASES.keys()))
    if match:
        return match
                
    return normalized

def parse_count(text: str) -> int:
    """Extracts numerical counts from text."""
    word_to_num = {
        "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
        "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10
    }
    digits = re.findall(r'\d+', text)
    if digits:
        return int(digits[0])
    for word, num in word_to_num.items():
        if word in text.lower():
            return num
    return 1

def get_standard_path(folder_name: str) -> str:
    """Returns absolute paths for common Windows folders."""
    home = str(Path.home())
    paths = {
        "downloads": str(Path(home) / "Downloads"),
        "documents": str(Path(home) / "Documents"),
        "desktop": str(Path(home) / "Desktop"),
        "pictures": str(Path(home) / "Pictures"),
        "videos": str(Path(home) / "Videos"),
        "music": str(Path(home) / "Music"),
        "appdata": os.getenv("APPDATA", home)
    }
    return paths.get(folder_name.lower(), home)

def format_response(status: str, result: Any) -> Dict[str, Any]:
    """Standardized JSON response format."""
    return {
        "status": "success" if status == "success" else "error",
        "result": str(result)
    }
