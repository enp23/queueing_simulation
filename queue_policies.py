from queue import Queue
from dataclasses import dataclass, field
from typing import Optional, List
from customer import Customer
import random
from abc import ABC, abstractmethod


class BaseQueuePolicy(ABC):
    """
    Abstract base class for all queue routing policies.

    Subclasses must implement:
      - enqueue: add a customer to the queue(s)
      - dequeue: retrieve the next customer for a given station
      - is_empty: return True if no customers are waiting
      - sizes: return current length of each queue as a list
    """
    @abstractmethod
    def enqueue(self, customer: Customer): pass
    
    @abstractmethod
    def dequeue(self, station_index: int) -> Optional[Customer]: pass
    
    @abstractmethod
    def is_empty(self) -> bool: pass
    
    @abstractmethod
    def sizes(self) -> List[int]: pass


@dataclass
class MultiQueue(BaseQueuePolicy):
    """
    Shared base for multi-queue policies (2A, 2B, 2C).
    Provides common dequeue, is_empty, and sizes behaviour,
    subclasses only need to define their enqueue routing logic.
    """
    num_stations: int = 5
    # default_factory ensures each instance gets its own list of queues, not a shared one
    queues: list = field(default_factory=lambda: [Queue() for _ in range(5)])

    def dequeue(self, station_index: int) -> Optional[Customer]:
        if not self.queues[station_index].empty():
            return self.queues[station_index].get()
        return None

    def is_empty(self) -> bool:
        return all(q.empty() for q in self.queues)

    def sizes(self) -> List[int]:
        return [q.qsize() for q in self.queues]


@dataclass
class SingleQueue(BaseQueuePolicy):
    """
    Option 1: Single shared queue across all 5 service stations.
    All arriving customers join one line and are served by whichever station is free next.
    """
    queue: Queue = field(default_factory=Queue)

    def enqueue(self, customer: Customer):
        self.queue.put(customer)

    def dequeue(self, station_index: int = 0) -> Optional[Customer]:
        # station_index is ignored — all stations draw from the same queue
        if not self.queue.empty():
            return self.queue.get()
        return None

    def is_empty(self) -> bool:
        return self.queue.empty()

    def sizes(self) -> List[int]:
        return [self.queue.qsize()]


@dataclass
class RoundRobinQueue(MultiQueue):
    """Option 2A: Customers are assigned to stations in order (1,2,3,4,5,1,2,...)."""
    next_station: int = 0

    def enqueue(self, customer: Customer):
        self.queues[self.next_station].put(customer)
        self.next_station = (self.next_station + 1) % self.num_stations  # Wraps back to 0 after the last station


@dataclass
class ShortestQueue(MultiQueue):
    """Option 2B: Each arriving customer joins the shortest queue at that moment."""
    def enqueue(self, customer: Customer):
        shortest = min(range(self.num_stations), key=lambda i: self.queues[i].qsize())
        self.queues[shortest].put(customer)


@dataclass
class RandomQueue(MultiQueue):
    """Option 2C: Each arriving customer is assigned to a randomly chosen queue."""
    def enqueue(self, customer: Customer):
        self.queues[random.randint(0, self.num_stations - 1)].put(customer)