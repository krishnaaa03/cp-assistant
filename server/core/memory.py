from collections import deque
from threading import Lock
from typing import Dict, List


class SessionMemoryManager:
    def __init__(self, max_messages: int = 15):
        self.max_messages = max_messages
        self._histories: Dict[str, deque] = {}
        self._hint_levels: Dict[str, int] = {}
        self._lock = Lock()

    def add_message(self, session_id: str, role: str, content: str) -> None:
        with self._lock:
            if session_id not in self._histories:
                self._histories[session_id] = deque(maxlen=self.max_messages)
            self._histories[session_id].append({"role": role, "content": content})

    def get_history(self, session_id: str) -> List[Dict[str, str]]:
        with self._lock:
            return list(self._histories.get(session_id, []))

    def get_formatted_history(self, session_id: str) -> str:
        history = self.get_history(session_id)
        if not history:
            return "No previous conversation."
        return "\n".join(f"{m['role'].upper()}: {m['content']}" for m in history)

    def increment_hint_level(self, session_id: str) -> int:
        with self._lock:
            current = self._hint_levels.get(session_id, 0)
            next_level = min(current + 1, 4)
            self._hint_levels[session_id] = next_level
            return next_level

    def get_hint_level(self, session_id: str) -> int:
        with self._lock:
            return self._hint_levels.get(session_id, 0)

    def reset_session(self, session_id: str) -> None:
        with self._lock:
            self._histories.pop(session_id, None)
            self._hint_levels.pop(session_id, None)


memory_manager = SessionMemoryManager(max_messages=15)
