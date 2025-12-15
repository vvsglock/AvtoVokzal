class Bus:
    def __init__(self, bus_id: int, bus_mark: str, bus_number: str, bus_capacity: int):
        self.bus_id = bus_id
        self.bus_mark = bus_mark
        self.bus_number = bus_number
        self.bus_capacity = bus_capacity

    def __str__(self):
        return f"{self.bus_id}: {self.bus_mark}, {self.bus_number}, {self.bus_capacity}"