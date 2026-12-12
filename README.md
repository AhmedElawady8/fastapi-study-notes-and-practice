# FastAPI Visual Study Notes & Practice

A beginner-friendly FastAPI study repository containing visual notes, a commented starter application, and five short hands-on exercises.

The exercises are intentionally small. They practise one concept at a time instead of building a large project.

## Repository structure

```text
fastapi-visual-study-notes/
│
├── FastAPI_Visual_Study_Notes.pdf
├── main.py
├── requirements.txt
├── README.md
│
└── notebooks/
    └── FastAPI_Practice_Exercises.ipynb
```

## Learning material

### 1. Visual study notes

Open **FastAPI_Visual_Study_Notes.pdf** for visual explanations of:

- FastAPI core concepts and the request-response lifecycle
- Endpoints and decorators
- HTTP methods: GET, POST, PUT, PATCH and DELETE
- Path parameters and function parameters
- Dictionary lookups
- Enum and allowed values
- Path parameters, query parameters and request bodies
- Built-in data validation and Pydantic
- Synchronous and asynchronous functions
- OpenAPI, Swagger UI and ReDoc
- Uvicorn and running the development server

### 2. Starter application

The `main.py` file contains the FastAPI examples used while studying:

- `GET /hello`
- `GET /hello/{name}`
- `GET /get_items/{country}`
- `GET /get_coupon/{code}`

The code includes English comments explaining each stage.

### 3. Practice notebook

Open `notebooks/FastAPI_Practice_Exercises.ipynb`.

It contains five short exercises:

| Exercise | Topic | What you practise |
|---|---|---|
| 1 | Path parameters and type hints | Create an endpoint that doubles a number |
| 2 | Query parameters | Search for food items using a keyword |
| 3 | Enum and validation | Create a country summary endpoint and test invalid values |
| 4 | POST and Pydantic | Accept and validate an order request body |
| 5 | PUT and DELETE | Update and delete a coupon |

Each exercise includes instructions, a code area, and simple checks to help you test your work.

The notebook also includes a final documentation check using Swagger UI and ReDoc, plus a short sync-versus-async review.

---

## Setup

### Requirements

- Python 3.10 or newer
- VS Code or JupyterLab
- Internet connection for installing the Python packages

### 1. Create a virtual environment

On Windows PowerShell:

```powershell
python -m venv .venv
```

### 2. Activate it

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can use the Python executable inside `.venv` directly, or adjust your local PowerShell execution policy.

### 3. Install the dependencies

```powershell
python -m pip install -r requirements.txt
```

---

## Run the FastAPI application

Run this command from the repository root, where `main.py` is located:

```powershell
python -m uvicorn main:app --reload --port 9000
```

Then open these addresses in your browser:

- API endpoint: `http://127.0.0.1:9000/hello`
- Swagger UI: `http://127.0.0.1:9000/docs`
- ReDoc: `http://127.0.0.1:9000/redoc`

Keep the terminal running while you use the API. Press `CTRL + C` to stop the server.

## Open the practice notebook

From the repository root, run:

```powershell
python -m jupyter lab
```

Open:

```text
notebooks/FastAPI_Practice_Exercises.ipynb
```

Run the notebook cells from top to bottom. Complete each exercise code cell before running its test cell.

### Important note about the notebook

The notebook imports the `app` object from `main.py` and adds practice endpoints to that app while the notebook kernel is running. These practice endpoints are registered in the notebook session; they are not automatically saved into `main.py`.

When you finish an exercise, you can copy your completed endpoint into `main.py` if you want it to be part of the application when you start Uvicorn.

---

## Suggested study order

1. Read the matching topic in the PDF.
2. Run and understand the relevant example in `main.py`.
3. Complete the matching notebook exercise without copying a solution.
4. Test your endpoint using the notebook checks.
5. Open `/docs` and inspect how FastAPI documents your endpoint.

## Official documentation

- FastAPI: https://fastapi.tiangolo.com/
- Python: https://docs.python.org/3/
- Pydantic: https://docs.pydantic.dev/

Happy learning!
