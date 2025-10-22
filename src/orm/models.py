from datetime import datetime
from sqlalchemy import String, Integer, DateTime, Boolean, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, declarative_base, relationship

Base = declarative_base()


class ExperimentSubject(Base):
    __tablename__ = "experiment_subject"

    experiment_id = mapped_column(
        Integer,
        ForeignKey("experiments.id"),
        primary_key=True,
    )
    subject_id = mapped_column(
        Integer,
        ForeignKey("subjects.id"),
        primary_key=True,
    )

    experiment = relationship("Experiment", back_populates="experiment_subject")
    subject = relationship("Subject", back_populates="experiment_subject")


class Experiment(Base):
    __tablename__ = "experiments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(30), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime)
    type: Mapped[int] = mapped_column(Integer)
    finished: Mapped[bool] = mapped_column(Boolean, default=False)
    data_points = relationship("DataPoint", back_populates="experiment")
    experiment_subject = relationship("ExperimentSubject", back_populates="experiment")

    def __str__(self):
        return f"id: {self.id} title: {self.title} created_at: {self.created_at} type: {self.type} finished: {self.finished}"


class DataPoint(Base):
    __tablename__ = "data_points"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    real_value: Mapped[float] = mapped_column(Float)
    target_value: Mapped[float] = mapped_column(Float)
    experiment_id: Mapped[int] = mapped_column(Integer, ForeignKey("experiments.id"))
    experiment = relationship("Experiment", back_populates="data_points")

    def __str__(self):
        return f"id: {self.id} real_value: {self.real_value} target_value: {self.target_value} experiment_id: {self.experiment_id}"


class Subject(Base):
    __tablename__ = "subjects"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    gdpr_accepted: Mapped[bool] = mapped_column(Boolean, default=False)
    age: Mapped[int] = mapped_column(Integer)
    experiment_subject = relationship("ExperimentSubject", back_populates="subject")
