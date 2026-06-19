from dataclasses import dataclass, field
from typing import Optional
from customer import Customer, customerIDType, durationType, timeType

@dataclass
class ServiceStation:
    station_id: int
    guest: Optional[Customer] = None  # Customer currently being served, None if idle
    remaining_time: durationType = 0  # Ticks left until current customer finishes
    busy_time: durationType = 0       # Cumulative ticks spent serving, used for occupancy %