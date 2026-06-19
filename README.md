# Queuing Simulation Programming Assignment

## Overview
This program is a simulation of different queuing policies across 5 service stations, 
comparing their impact on average waiting time.

## Queuing Policies
- **Option 1**: Single shared queue
- **Option 2A**: Round robin
- **Option 2B**: Shortest queue
- **Option 2C**: Random queue

## How to Run
```bash
python3 main.py
```

## Parameters
Set in main.py:
- D: Duration of simulation (minutes)
- A: Average arrival rate (minutes between arrivals)
- S: Average service rate (minutes per customer)

## Output
For each queuing policy:
- Simulation duration
- Average and maximum waiting time
- Queue max length
- Occupancy rate per service station

## Files
- main.py: Defines simulation parameters
- simulation.py: Core simulation logic
- queue_policies.py: All queuing policy implementations
- customer.py: Customer data type
- service_station.py: Service station data type