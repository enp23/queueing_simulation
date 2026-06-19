from simulation import run_simulation
from queue_policies import SingleQueue, RoundRobinQueue, ShortestQueue, RandomQueue
import random

def print_results(name, waiting_times, stations, max_queue_lengths, actual_duration, input_duration):
    """Prints simulation results for each queue policy."""
    print(f"\n--- {name} ---")
    print(f"Simulation duration: {actual_duration} mins (input was {input_duration} mins)")
    if waiting_times:
        print(f"Avg waiting time: {sum(waiting_times)/len(waiting_times):.2f} mins")
        print(f"Max waiting time: {max(waiting_times)} mins")
    for i, max_len in enumerate(max_queue_lengths):
        print(f"Queue {i+1} max length: {max_len}")
    for s in stations:
        print(f"Station {s.station_id} occupancy: {s.busy_time/actual_duration*100:.1f}%")


def main():
    """Entry point: configures and runs the simulation for all queue policies."""
    random.seed(42)  # Fixed seed for reproducibility across policy comparisons
    
    # Simulation parameters
    D = 1000  # duration (ticks)
    A = 2     # avg ticks between arrivals
    S = 12    # avg ticks per service; S >> 5*A ensures stations aren't overwhelmed

    policies = {
        "Option 1 - Single Queue":    SingleQueue(),    # one shared queue for all stations
        "Option 2A - Round Robin":    RoundRobinQueue(), # rotate customers across stations
        "Option 2B - Shortest Queue": ShortestQueue(),   # assign to shortest queue
        "Option 2C - Random Queue":   RandomQueue(),     # assign to random queue
    }

    for name, policy in policies.items():
        waiting_times, stations, max_queue_lengths, actual_duration = run_simulation(D, A, S, policy)
        print_results(name, waiting_times, stations, max_queue_lengths, actual_duration, D)

if __name__ == "__main__":
    main()
