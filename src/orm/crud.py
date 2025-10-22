from sqlalchemy import Engine, select, update, delete
from sqlalchemy.orm import Session

from orm.models import Experiment, DataPoint, Subject


def add_records(engine: Engine, records: list[Experiment] | list[DataPoint]):
    with Session(engine) as session:
        session.add_all(records)
        session.commit()


def get_records(engine: Engine, table: Experiment | DataPoint | Subject):
    with Session(engine) as session:
        return session.scalars(select(table)).all()


def finish_experiments(engine: Engine):
    with Session(engine) as session:
        stmt = (
            update(Experiment).where(Experiment.finished == False).values(finished=True)
        )
        result = session.execute(stmt)
        session.commit()
        return result.rowcount


def delete_all_records(engine: Engine, table: Experiment | DataPoint | Subject):
    with Session(engine) as session:
        stmt = delete(table)
        result = session.execute(stmt)
        session.commit()
        return result.rowcount
