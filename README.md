# ORM Project

This project demonstrates the use of an Object-Relational Mapper (ORM) with Python, including database migrations with Alembic and testing.

## Installation

To set up the project, follow these steps:

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    cd <repository_name>
    ```

2.  **Install dependencies using Poetry:**

    If you don't have Poetry installed, you can install it by following the instructions on the [official Poetry website](https://python-poetry.org/docs/#installation).

    Once Poetry is installed, navigate to the project's root directory and install the dependencies:

    ```bash
    poetry install
    ```

## Usage

### Running the application to setup database

To execute the main ORM application, which create and setup the database, use Poetry to run the `main.py` script:

```bash
poetry run setup_db
```

### Database Migrations with Alembic

Alembic is used for database schema migrations.

1.  **Initialize Alembic (if not already done):**

    ```bash
    alembic init alembic
    ```
    (This step is usually done once when setting up the project. If `alembic` directory already exists, skip this.)

2.  **Generate a new migration:**

    When you make changes to your ORM models (e.g., add a new table, modify a column), you'll need to generate a new migration script.

    ```bash
    alembic revision --autogenerate -m "Description of your migration"
    ```

3.  **Apply migrations to the database:**

    To update your database schema to the latest version, run the upgrade command:

    ```bash
    alembic upgrade head
    ```

4.  **Revert migrations (if needed):**

    To revert the last migration:

    ```bash
    alembic downgrade -1
    ```

    To revert to a specific revision:

    ```bash
    alembic downgrade <revision_id>
    ```
### Reviewing tables schema and relationship

To execute the review, which displays tables schema and relationships, use Poetry to run the `review.py` script:

```bash
poetry run review_db
```

  