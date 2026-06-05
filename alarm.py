from dataclasses import dataclass
from datetime import time


@dataclass
class Alarm:
    id: int
    alarm_time: time
    days: list[str]
    message: str
    active: bool = True