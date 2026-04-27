# Inventory Management System (Flask REST API + CLI)

A backend inventory management project with a Flask REST API and a terminal-based CLI client. The CLI uses the API to perform CRUD operations on inventory items.

## Features

- Inventory CRUD operations via REST API
- CLI client for command-line inventory management
- JSON-based API request and response payloads
- Unit tests for API behavior

## Tech Stack

- Python 3
- Flask
- Flask-CORS
- Requests
- Pytest

## Project Structure

- `cli.py` - CLI client entrypoint
- `cli/cli.py` - CLI implementation and menu logic
- `server/` - Flask server package
- `tests/test_app.py` - API tests
- `requirements.txt` - dependency list

## Prerequisites

- Python 3.8+
- `pip`

## Installation

1. Clone the repository:

    ```bash
    git clone <repository-url>
    ```

2. Change into the project directory:

    ```bash
    cd inventory-system
    ```

3. Install dependencies using `pipenv`:

    ```bash
    pipenv install
    ```

4. Activate the Pipenv shell:

    ```bash
    pipenv shell
    ```

If you prefer a standard virtual environment instead of `pipenv`, use these steps:

1. Create a virtual environment:

    ```bash
    python3 -m venv .venv
    ```

2. Activate the virtual environment:

    ```bash
    source .venv/bin/activate
    ```

3. Install dependencies:

    ```bash
    pip install -r requirements.txt
    ```

## Running the API Server

The CLI client expects the backend API to be available at `http://localhost:5000`.

Start the Flask server in a separate terminal.

```bash
export FLASK_APP=app.py
flask run
```

or

```bash
python app.py
```

## Running the CLI Client

With the API server running, start the CLI:

```bash
python cli.py
```

The CLI supports:

- View all inventory items
- View a single item by ID
- Add a new inventory item
- Update an existing item
- Delete an item

## API Endpoints

Based on the current CLI and tests, the API includes:

- `GET /inventory` - list inventory items
- `GET /inventory/<id>` - get a single item
- `POST /inventory` - create a new item
- `PATCH /inventory/<id>` - update an item
- `DELETE /inventory/<id>` - delete an item
- `GET /search` - search inventory (query parameters required)
- `POST /inventory/import` - import item data

## Testing

Run tests with:

```bash
pytest
```

## Author

- Dennis Kiboi

## Contributing

Contributions are welcome. Please open a pull request or issue with a clear description of the proposed change and any relevant tests.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
