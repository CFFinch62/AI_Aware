from dataclasses import dataclass, field, asdict
from typing import List, Optional
from datetime import datetime
import uuid

@dataclass
class UsageLog:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    date: str = field(default_factory=lambda: datetime.now().isoformat())
    project: str = ""
    metric: str = "" # e.g., "Tokens", "Hours", "requests"
    amount: str = ""
    notes: str = ""

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def from_dict(data):
        return UsageLog(**data)

@dataclass
class Account:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    service_name: str = ""
    username: str = ""
    password: str = ""
    plan: str = ""
    price: str = ""
    usage_logs: List[UsageLog] = field(default_factory=list)
    api_config: dict = field(default_factory=dict) # Stores 'provider', 'api_key', etc.
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

    def to_dict(self):
        data = asdict(self)
        data['usage_logs'] = [log.to_dict() for log in self.usage_logs]
        return data

    @staticmethod
    def from_dict(data):
        logs_data = data.pop('usage_logs', [])
        account = Account(**data)
        account.usage_logs = [UsageLog.from_dict(log) for log in logs_data]
        return account
