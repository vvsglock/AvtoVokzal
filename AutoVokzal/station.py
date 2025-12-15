class Station:
    def __init__(self, station_id: int, name_station: str):
        self.station_id = station_id
        self.name_station = name_station

    def __str__(self):
        return f"{self.station_id}: {self.name_station}"