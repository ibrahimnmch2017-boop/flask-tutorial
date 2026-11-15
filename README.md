    # Flask API & Automated Testing Suite

    A minimal, production-style Flask REST API demonstrating defensive
    input validation, HTTP status code handling, and an automated test
    suite powered by `pytest`.

    ## 🚀 Features & Endpoints

    | Method | Endpoint | Description | Sample Output |
    | :--- | :--- | :--- | :--- |
    | `GET` | `/` | Root greeting | Plain text `"Hello World"` |
    | `GET` | `/health` | Service health monitor | `{"service":
    "flask-tutorial", "status": "healthy"}` |
    | `GET` | `/api/square?number=7` | Validates & squares integer |
    `{"number": 7, "square": 49}` |
    | `GET` | `/api/cube?number=3` | Validates & cubes integer |
    `{"number": 3, "cube": 27}` |

    * **Defensive Error Handling:** Returns HTTP `400 Bad Request` with
    structured error messages for missing parameters or non-integer inputs.

    ---

    ## 🛠️ Setup & Local Installation

    1. **Clone the repository:**
       ```bash
       git clone https://github.com/ibrahimnmch2017-boop/flask-tutorial.git
       cd flask-tutorial

  2. Create and activate a virtual environment:
    python -m venv .venv
    source .venv/Scripts/activate     # On Windows (Git Bash)
    # source .venv/bin/activate       # On macOS/Linux

  3. Install dependencies:
    pip install -r requirements.txt

  ──────
  ## 🧪 Running Automated Tests

  Run the full automated test suite with pytest:

    pytest

  All 4 test cases (mock client requests, status code assertions, and JSON
  payload checks) run and pass in under 0.3 seconds.
  ──────
  ## 💻 Running the Development Server

    python -m flask --app hello run

  Access the server at http://127.0.0.1:5000.


    ---