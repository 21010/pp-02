from random import randint, random
import datetime
from sqlalchemy import create_engine

from orm.models import Experiment, DataPoint
from orm.crud import add_records, get_records, finish_experiments, delete_all_records


def main():
    # połączenie do bazy sqlite (res/experiments.db)
    engine = create_engine("sqlite:///res/experiments.db")

    # tworzenie tabel Experiment (experiment) i DataPoint (data_point)
    Experiment.metadata.create_all(engine)
    DataPoint.metadata.create_all(engine)

    # dodanie 2 wierszy do tabeli Experiments
    # przygotowanie rekordów
    experiments = [
        Experiment(
            title=f"Experiment {x}",
            created_at=datetime.datetime.now(),
            type=y,
        )
        for x, y in zip(range(1, 3), range(1, 3))
    ]
    # dodanie rekordów do tabeli
    add_records(engine, experiments)

    # dodatnie 10 wierszy do tabeli DataPoints
    data_points = [
        DataPoint(
            real_value=float(x / (1 + random())),
            target_value=float(x ** (1 + random())),
            experiment_id=randint(1, 2),
        )
        for x in range(1, 11)
    ]
    add_records(engine, data_points)

    # pobranie i wyświetlenie informacji o nowo dodanych wierszach
    print("Experiments:")
    for experiment in get_records(engine, Experiment):
        print(experiment)

    print("DataPoints:")
    for data_point in get_records(engine, DataPoint):
        print(data_point)

    # aktualizacja wszystkich wierszy Experiments poprzez ustawienie finished na True
    updated_count = finish_experiments(engine)
    print(f"\nUpdated {updated_count} experiments to finished=True.")

    # usunięcie wszystkich wierszy z obu tabel
    delete_all_records(engine, Experiment)
    delete_all_records(engine, DataPoint)

    # zamknięcie połączenia
    engine.dispose()


if __name__ == "__main__":
    main()
