from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    uid: str
    email: str
    name: Optional[str] = None
    created_at: Optional[str] = None
