from dataclasses import dataclass
from typing import Optional

@dataclass
class Account:
    number: str
    balance: float = 0.0
    created_at: Optional[str] = None
