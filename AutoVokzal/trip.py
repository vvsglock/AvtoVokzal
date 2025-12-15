class Trip:
    def __init__(self, trip_id: int, station_id: int, bus_id: int, out_time: str):
        self.trip_id = trip_id
        self.station_id = station_id
        self.bus_id = bus_id
        self.out_time = out_time

    def __str__(self):
        return f"{self.trip_id}: {self.station_id}, {self.bus_id}, {self.out_time}"