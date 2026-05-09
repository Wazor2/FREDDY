import re
from typing import Dict, Any, List, Optional
from .utility import (
    normalize_text, 
    resolve_app_name, 
    parse_count, 
    logger, 
    APP_ALIASES, 
    SYSTEM_ALIASES
)

class IntentParser:
    """
    Advanced Intent Parser for Freddy v2.
    Implements priority-based routing to avoid greedy app-matching collisions.
    """

    def __init__(self):
        self.history: List[List[Dict[str, Any]]] = []

    def parse(self, command: str) -> List[Dict[str, Any]]:
        """Parses a command, supporting multi-action split and full history repeat."""
        logger.info(f"Parsing command: {command}")
        
        # 1. Handle repeat action "again" (Fix: repeat ALL previous intents)
        if normalize_text(command) == "again":
            if self.history:
                logger.info("Repeating full previous command chain.")
                return self.history[-1]
            return []

        # 2. Split multi-actions
        parts = re.split(r'\s+and\s+|\s*&\s*', command, flags=re.IGNORECASE)
        intents = []

        for part in parts:
            intent = self._parse_single_intent(part)
            if intent and intent["action"] != "unknown":
                intents.append(intent)
        
        if intents:
            self.history.append(intents)
            
        return intents

    def _parse_single_intent(self, text: str) -> Dict[str, Any]:
        """Priority-based semantic routing."""
        text = text.lower().strip()
        
        # PRIORITY 1: SYSTEM & FREDDY CONTROL
        for action, aliases in SYSTEM_ALIASES.items():
            if any(alias in text for alias in [action] + aliases):
                if any(kw in text for kw in ["pc", "computer", "system", "laptop"]):
                    return {"action": f"system_{action}", "target": "pc", "params": {}}
                if any(kw in text for kw in ["freddy", "yourself", "assistant", "bot"]):
                    return {"action": f"freddy_{action}", "target": "freddy", "params": {}}

        # PRIORITY 2: WINDOW CONTROL (Evaluating before App Control to avoid "close window" -> "close app" collision)
        if any(kw in text for kw in ["window", "desktop", "minimize", "maximize", "switch", "alt tab"]):
            params = {}
            if "minimize" in text: params["sub_action"] = "minimize_all" if "all" in text else "minimize"
            elif "maximize" in text: params["sub_action"] = "maximize"
            elif "close" in text: params["sub_action"] = "close"
            elif "desktop" in text: params["sub_action"] = "show_desktop"
            elif "switch" in text or "tab" in text: params["sub_action"] = "switch"
            
            if params:
                return {"action": "window_control", "target": "window", "params": params}

        # PRIORITY 3: BROWSER & SEARCH
        if any(kw in text for kw in ["search", "google", "youtube", "browser", "website", "url", "http"]):
            params = {}
            # Extract count for "open 3 browser windows"
            params["count"] = parse_count(text)
            if "search" in text:
                params["query"] = text.split("search")[-1].strip()
                return {"action": "browser_control", "target": "google", "params": params}
            
            # URL Detection
            url_match = re.search(r'(https?://\S+|www\.\S+|\w+\.(com|org|net|io|edu))', text)
            if url_match:
                return {"action": "open_url", "target": url_match.group(0), "params": {}}
            
            if "youtube" in text:
                return {"action": "open_url", "target": "youtube.com", "params": {}}
            
            if "browser" in text:
                return {"action": "browser_control", "target": "browser", "params": params}

        # PRIORITY 4: VOLUME & MEDIA
        if any(kw in text for kw in ["volume", "mute", "unmute", "play", "pause", "next", "previous", "song", "music"]):
            if any(kw in text for kw in ["volume", "mute", "unmute"]):
                params = {}
                if "up" in text or "increase" in text: params["direction"] = "up"
                elif "down" in text or "decrease" in text: params["direction"] = "down"
                elif "mute" in text: params["state"] = "mute"
                elif "unmute" in text: params["state"] = "unmute"
                level = re.search(r'(\d+)%', text) or re.search(r'to (\d+)', text)
                if level: params["level"] = int(level.group(1))
                return {"action": "volume_control", "target": "system", "params": params}
            else:
                params = {"sub_action": "play_pause"}
                if "next" in text: params["sub_action"] = "next"
                elif "previous" in text or "back" in text: params["sub_action"] = "previous"
                return {"action": "media_control", "target": "player", "params": params}

        # PRIORITY 5: FILE CONTROL
        if any(kw in text for kw in ["folder", "directory", "downloads", "documents", "desktop", "create", "make"]):
            params = {}
            if "open" in text or "show" in text:
                params["sub_action"] = "open"
                for folder in ["downloads", "documents", "desktop", "pictures"]:
                    if folder in text: return {"action": "file_control", "target": folder, "params": params}
            elif "create" in text or "make" in text:
                params["sub_action"] = "create"
                target = text.split("folder")[-1].strip()
                return {"action": "file_control", "target": target, "params": params}

        # PRIORITY 6: APP CONTROL (Generic Fallback)
        app_actions = {"open": ["launch", "start", "run"], "close": ["kill", "stop", "terminate", "exit"], "restart": ["reboot app"]}
        for action, aliases in app_actions.items():
            if any(alias in text for alias in [action] + aliases):
                clean_text = re.sub(rf"({'|'.join([action] + aliases)})", "", text).strip()
                clean_text = re.sub(r'(the|an|a|application|app)', '', clean_text).strip()
                count = parse_count(clean_text)
                clean_text = re.sub(r'\d+|one|two|three|four|five', '', clean_text).strip()
                return {"action": f"{action}_app", "target": resolve_app_name(clean_text), "params": {"count": count}}

        return {"action": "unknown", "target": None, "params": {}}
