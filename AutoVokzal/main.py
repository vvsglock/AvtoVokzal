from logic import Logic

def main():
    logic = Logic()

    logic.load_stations()
    logic.load_buses()
    logic.load_trips()

    print("1. Сколько выполняется рейсов до каждой станции? ")
    print("2. Каково общее количество пассажиров? ")

    x = int(input())

    if x == 1:
        data = logic.get_trips_to_station()
        file_name = "trips_to_station.json"

        logic.write_to_json(file_name, data)
        print(f"Отчет успешно сформирован в {file_name}")

    elif x == 2:
        data = logic.get_total_passengers()
        file_name = "total_passengers.json"

        logic.write_to_json(file_name, data)
        print(f"Отчет успешно сформирован в {file_name}")

    else:
        print("Не знаю такой команды")


if __name__ == "__main__":
    main()