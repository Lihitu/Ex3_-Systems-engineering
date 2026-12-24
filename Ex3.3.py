from abc import ABC, abstractmethod

# ----- Mediator Interface -----
class Mediator(ABC):
    @abstractmethod
    def register(self, colleague):
        pass

    @abstractmethod
    def request_landing(self, aircraft):
        pass

    @abstractmethod
    def runway_cleared(self, aircraft):
        pass

# ----- Base Colleague -----
class Colleague(ABC):
    def __init__(self, mediator):
        self.mediator = mediator

    @abstractmethod
    def receive_message(self, message):
        pass

# ----- Concrete Mediator -----
class ControlTower(Mediator):
    def __init__(self):
        self.aircrafts = []
        self.runway_free = True

    def register(self, colleague):
        self.aircrafts.append(colleague)
        pass

    def request_landing(self, aircraft):
        if self.runway_free:
            self.runway_free = False
            aircraft.receive_message("Landing approved.")
            for colleague in self.aircrafts:
                if colleague is not aircraft:
                    colleague.receive_message("Runway busy, please wait.")
        else:
            aircraft.receive_message("Landing denied, runway is busy.")
        pass

    def runway_cleared(self, aircraft):
        self.runway_free = True
        for a in self.aircrafts:
            if a is not aircraft:
                a.receive_message("Runway is now free.")


# ----- Concrete Colleague -----
class Aircraft(Colleague):
    def __init__(self, flight_id, mediator):
        self.flight_id = flight_id
        super().__init__(mediator)
        pass

    def request_landing(self):
        print(f"{self.flight_id}: Requesting permission to land.")
        self.mediator.request_landing(self)
        pass

    def receive_message(self, message):
        print(f"{self.flight_id} received: {message}")
        pass

    def clear_runway(self):
        print(f"{self.flight_id}: Runway cleared.")
        self.mediator.runway_cleared(self)

if __name__ == "__main__":
    tower = ControlTower()
    f1 = Aircraft("EL-AL 001", tower)
    f2 = Aircraft("LH 686", tower)
    f3 = Aircraft("BA 165", tower)
    tower.register(f1)
    tower.register(f2)
    tower.register(f3)
    print("--- f1 requests landing ---")
    f1.request_landing()
    print("\n--- f2 requests landing ---")
    f2.request_landing()

    print("\n--- f1 clears runway & f2 requests landing again ---")
    f1.clear_runway()
    f2.request_landing()