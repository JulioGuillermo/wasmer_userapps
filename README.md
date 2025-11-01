# Wasmer Userapps Project Guide

This README provides instructions on how to set up and run the project, load fixtures, perform migrations, and access the GraphQL API.

## Prerequisites

Make sure you have `Python 3.x` and `pip` installed.

## Virtual Environment Setup

It is highly recommended to use a virtual environment for this project.

1.  **Create the virtual environment:**

    ```bash
    python3 -m venv .venv
    ```

2.  **Activate the virtual environment:**
    - On Linux/macOS:
      ```bash
      source .venv/bin/activate
      ```
    - On Windows:
      ```bash
      .venv\Scripts\activate
      ```

## Installing Dependencies

Once the virtual environment is activated, you have two options to install project dependencies:

### Using `pip` (if you have `requirements.txt`)

If your project uses `requirements.txt` to manage dependencies, install them as follows:

```bash
pip install -r requirements.txt
```

### Using `uv` (if you have `pyproject.toml`)

If your project uses `pyproject.toml` and `uv` to manage dependencies, install them like this:

```bash
uv sync
```

## Database Migrations

Before running the server, apply migrations to set up the database:

```bash
python manage.py migrate
```

## Loading Fixtures

Fixtures are pre-loaded example data for the database. To load the fixtures, you can use the following command:

```bash
python manage.py loaddata simpleapp/fixtures/user_fixtures.json simpleapp/fixtures/app_fixtures.json
```

If a `load_fixtures` bash script exists in the project root, you can use it:

```bash
./load_fixtures
```

## Running the Project

To start the Django development server:

```bash
python manage.py runserver
```

The server will be available by default at `http://127.0.0.1:8000/`.

## Accessing the GraphQL API

Once the server is running, you can access the GraphQL Playground (GraphiQL) at:

```
http://127.0.0.1:8000/graphql/
```

Here you can explore the schema, build, and execute your queries.

## Location of GraphQL Queries

Example GraphQL queries can be found in the file:

```
queries.gql
```

You can copy and paste these queries directly into the GraphiQL Playground to test the API.
