from station import Station
from bus import Bus
from trip import Trip
import json

class Logic:
    def __init__(self):
        self.stations = []
        self.buses = []
        self.trips = []

    def load_stations(self) -> None:
        with open("stations.txt", "r", encoding="utf-8") as f:
            for line in f:
                station_id, station_name = line.strip().split(";")

                station_id = int(station_id)
                station_name = str(station_name)

                station = Station(station_id, station_name)
                self.stations.append(station)

    def load_buses(self):
        with open("buses.txt", "r", encoding="utf-8") as f:
            for line in f:
                bus_id, bus_mark, bus_number, bus_capacity = line.strip().split(";")

                bus_id = int(bus_id)
                bus_mark = str(bus_mark)
                bus_number = str(bus_number)
                bus_capacity = int(bus_capacity)

                bus = Bus(bus_id, bus_mark, bus_number, bus_capacity)
                self.buses.append(bus)

    def load_trips(self):
        with open("trips.txt", "r", encoding="utf-8") as f:
            for line in f:
                trip_id, station_id, bus_id, out_time = line.strip().split(";")

                trip_id = int(trip_id)
                station_id = int(station_id)
                bus_id = int(bus_id)
                out_time = str(out_time)

                trip = Trip(trip_id, station_id, bus_id, out_time)
                self.trips.append(trip)

    def get_trips_to_station(self):
        result = {}

        for station in self.stations:
            count = sum(1 for t in self.trips if t.station_id == station.station_id)
            result[station.name_station] = count

        return result

    def get_total_passengers(self):
        bus_capacity = {b.bus_id: b.bus_capacity for b in self.buses}
        total = sum(bus_capacity[t.bus_id] for t in self.trips)

        return {"total_get_total_passengers": total}

    @staticmethod
    def write_to_json(file_name, data):
        with open(file_name, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)