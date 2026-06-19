from dataclasses import dataclass

# Type aliases to make field intentions clearer in dataclass definitions
customerIDType = int
durationType = int
timeType = int

@dataclass
class Customer:
    id: customerIDType
    arrival_time: timeType
    service_time: durationType
