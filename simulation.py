import random
from typing import List
from customer import Customer, customerIDType, durationType, timeType
from service_station import ServiceStation


def run_simulation(duration: durationType, arrival_rate: durationType, service_rate: durationType, queue_policy) -> tuple:
    """
    Runs the queuing simulation for the specified duration, arrival rate, service rate,
    and queue policy. Returns waiting times, station stats, max queue lengths, and 
    actual simulation duration.
    """
    # Initialize 5 service stations, waiting time tracker, and customer ID counter
    stations = [ServiceStation(station_id=i+1) for i in range(5)]
    time: timeType = 1
    waiting_times: List[durationType] = []
    max_queue_lengths: List[int] = []
    next_id: customerIDType = 1

    while ongoing_simulation(time, duration, stations, queue_policy):
        # Advance one time step: check for new arrival, then assign waiting customers to free stations
        
        if new_customer(time, duration, arrival_rate):
        # Service time is uniformly distributed between 1 and 2*mean-1,
        # giving an average of service_rate without allowing 0-length service
            service_time = random.randint(1, 2 * service_rate - 1)
            c = Customer(id=next_id, arrival_time=time, service_time=service_time)
            next_id += 1
            queue_policy.enqueue(c)  # Routing behaviour depends on policy (single, round-robin, etc.)

        # Track running maximum queue length per queue across all time steps
        current_sizes = queue_policy.sizes()
        if not max_queue_lengths:
            max_queue_lengths = current_sizes # First time step: initialize directly
        else:
            max_queue_lengths = [max(max_queue_lengths[i], current_sizes[i]) 
                                for i in range(len(current_sizes))]
        
        # Update each service station for the current time step
        for i, station in enumerate(stations):

            if station.remaining_time > 1:
                # Mid-service: decrement countdown and accumulate busy time
                station.remaining_time -= 1
                station.busy_time += 1
            # Station finishes serving current customer, record their waiting time
            elif station.remaining_time == 1:
                # Final tick of service: record total time customer spent in system
                # (arrival_time to now covers both wait and service)
                station.remaining_time = 0
                waiting_times.append(time - station.guest.arrival_time)
                station.busy_time += 1
            
            # If station just freed up (or was already free), pull next customer from queue.
            # Checked separately so a newly freed station can start serving in the same tick.
            if station.remaining_time == 0:
                c = queue_policy.dequeue(i)
                if c:
                    station.guest = c
                    station.remaining_time = c.service_time

        time += 1

    return waiting_times, stations, max_queue_lengths, time


def ongoing_simulation(time: int, duration: int, stations: list, queue_policy) -> bool:
    """
    Returns True if the simulation should continue running.
    Simulation continues until duration is reached, all stations are idle,
    and all queues are empty.
    """
    if time <= duration:
        return True   # Still within arrival window
    
    # Past the arrival window: drain remaining customers before stopping
    all_idle = all(s.remaining_time == 0 for s in stations)
    return not (all_idle and queue_policy.is_empty())


def new_customer(time: int, duration: int, arrival_rate: int) -> bool:
    """
    Returns True if a new customer arrives at the current time step.
    Customers only arrive before the simulation duration ends,
    with probability based on the arrival rate.

    A rate of e.g. 5 means one arrival every 5 ticks on average (p=0.2 per tick).
    """
    return time < duration and random.random() < 1 / arrival_rate