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

    # 3 different parameter sets to test
    parameter_sets = [
        {"D": 1000, "A": 2, "S": 12,  "label": "Simulation 1 (S=12)"},
        {"D": 1000, "A": 2, "S": 8, "label": "Simulation 2 (S=8)"},
        {"D": 1000, "A": 2, "S": 16, "label": "Simulation 3 (S=16)"},
    ]

    for params in parameter_sets:
        random.seed(42)  # random seed for each simulation

        print(f"\n{'='*50}")
        print(f"{params['label']}")
        print(f"{'='*50}")

        # reinitialize policies for each simulation 
        policies = {
            "Option 1 - Single Queue":    SingleQueue(),
            "Option 2A - Round Robin":    RoundRobinQueue(),
            "Option 2B - Shortest Queue": ShortestQueue(),
            "Option 2C - Random Queue":   RandomQueue(),
        }

        for name, policy in policies.items():
            waiting_times, stations, max_queue_lengths, actual_duration = run_simulation(
                params["D"], params["A"], params["S"], policy
            )
            print_results(name, waiting_times, stations, max_queue_lengths,
                        actual_duration, params["D"])


if __name__ == "__main__":
    main()