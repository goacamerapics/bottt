import secrets
from typing import Dict


class SessionStore:
    def __init__(self):
        self.sessions: Dict[str, dict] = {}

    def create_session(self) -> str:
        sid = secrets.token_urlsafe(16)
        self.sessions[sid] = {}
        return sid

    def exists(self, sid: str) -> bool:
        return sid in self.sessions
