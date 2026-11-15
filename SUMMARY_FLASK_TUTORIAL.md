# Flask API & Automated Testing Suite (Roadmap Step 3 Summary)

> **Repository:** [https://github.com/ibrahimnmch2017-boop/flask-tutorial](https://github.com/ibrahimnmch2017-boop/flask-tutorial)  
> **Student:** Ibrahim Nurjasman Nugroho  
> **Completion Date:** 15 November 2026  
> **Status:** 100% COMPLETE & VERIFIED LIVE ON GITHUB  

---

## 📌 1. Executive Summary

Roadmap Step 3 focused on transitioning from simple scripting into **production-grade application engineering and automated software testing**. 

Over 3 structured days, we developed an isolated REST API using Flask, implemented defensive input validation, authored an automated unit testing suite with `pytest`, applied Test-Driven Development (TDD), and completed a professional Git feature-branching workflow, culminating in an authenticated push to GitHub.

```mermaid
flowchart LR
    A["Day 1: REST API & .venv<br/>(Endpoints, Validation, JSON)"] --> B["Day 2: Automated Testing<br/>(Pytest, Fixtures, Assertions)"]
    B --> C["Day 3: DevOps & TDD Drill<br/>(Branching, RED &rarr; GREEN, Merge)"]
    C --> D["GitHub Deployment<br/>(Clean Commit History)"]
```

---

## 🧠 2. Core Concepts Explained

### 2.1 Virtual Environments (`.venv`) vs. Global System Python
* **The Problem:** Installing Python packages globally (`C:\Python314`) causes dependency conflicts ("dependency hell") when Project A requires Flask 2.0 and Project B requires Flask 3.1.
* **The Solution:** A virtual environment (`.venv`) is a dedicated sandbox containing its own Python interpreter and isolated `site-packages` folder.
* **Under the Hood (`source .venv/Scripts/activate`):** The activation script temporarily alters the terminal's `PATH` environment variable, placing `.venv/Scripts/` at the front so `python` and `pip` automatically reference the sandbox.

---

### 2.2 Dependency Freezing (`pip freeze > requirements.txt`)
* **`pip freeze`:** Queries the active Python environment and prints every installed package with its exact pinned version (`Package==x.y.z`).
* **`>` (Redirection Operator):** A shell operator that routes standard output (stdout) away from the monitor screen and writes it into a file on disk.
* **Why `.venv` is never committed to Git:** A `.venv` directory contains hundreds of megabytes of OS-specific binary executables. Instead of committing the environment, developers commit `requirements.txt` (the recipe). Anyone cloning the project can recreate the identical environment with:
  ```bash
  pip install -r requirements.txt
  ```

---

### 2.3 REST API Architecture & HTTP Standards
* **APIs vs. Webpages:** Standard web servers serve HTML for human eyes. APIs serve structured **JSON** (`application/json`) designed for consumption by mobile applications, frontend frameworks (React, Flutter), or automated cloud services.
* **The `/health` Heartbeat Route:** In cloud environments (Kubernetes, AWS, Google Cloud), orchestrators periodically ping `/health`. An HTTP `200 OK` confirms the container is alive. If the server freezes, the cloud monitor detects non-200 responses and restarts the service.
* **Query Parameters (`?key=value`):** Data passed after a `?` delimiter in the URL. Handled safely in Flask via `request.args.get("key")`.
* **Defensive Input Validation:**
  1. *Presence Check:* Ensuring required parameters are present (`if not param:`).
  2. *Type Coercion & Exception Handling:* Since all URL parameters arrive as strings, converting to integers via `try: int(param) except ValueError:` prevents unhandled crashes.
* **HTTP Status Codes:**
  * `200 OK`: Successful operation.
  * `400 Bad Request`: Client error (e.g., missing parameter or passing `"apple"` instead of an integer).
  * `500 Internal Server Error`: Unhandled server crash (prevented via defensive code).

---

### 2.4 Automated Testing with `pytest`
* **Why Automated Testing?** Manual testing (opening a browser, typing URLs, clicking) fails at scale. In production systems with hundreds of routes, manual checks take hours and miss edge cases. Automated tests verify the entire codebase in milliseconds.
* **Flask Test Client (`app.test_client()`):** A mock browser provided by Flask that dispatches requests directly into Python memory without needing a live network socket or running server.
* **Pytest Fixtures (`@pytest.fixture`):** Modular setup functions that provide dependencies (like the test client) to test functions on demand.
* **Testing Values & Avoiding Traps:**
  * Avoid `0`, `1`, and `2` for arithmetic power testing: $0^x = 0$, $1^x = 1$, and $2^2 = 2 \times 2 = 2 + 2 = 4$ (masking logic bugs).
  * **$7^2 = 49$** is unambiguous for squaring ($7 \times 2 = 14 \neq 49$).
  * **$3^3 = 27$** is easily calculated mentally while remaining distinct from $3^2 = 9$ and $3 \times 3 = 9$.

---

### 2.5 The DevOps Git Drill & TDD (Test-Driven Development)
* **TDD "Red-Green-Refactor" Cycle:**
  1. **RED:** Write the test *before* the implementation. Run `pytest` and confirm it fails (`assert 404 == 200`). This proves the test is active and accurate.
  2. **GREEN:** Write the minimal application code to fulfill the test. Run `pytest` and watch it pass (`200 OK`).
  3. **Regression Prevention:** Every test run re-verifies all historical endpoints (`/`, `/health`, `/api/square`), proving new features didn't break old functionality.
* **Feature Branching:** Protecting `main` by isolating new development on `feature/cube-endpoint`.
* **Fast-Forward Merges:** Because `main` remained unchanged during feature development, Git simply moves the `main` pointer forward to match the feature branch.
* **Hygiene Commands:**
  * `git branch -d <branch>`: Safely removes merged branch pointers to prevent branch clutter.
  * `git rm -r --cached <path>`: Untracks accidentally committed cache files from Git without deleting them from the local filesystem.

---

## 🛠️ 3. Troubleshooting Case Studies (All Encountered Traps & Fixes)

| Case | Symptom / Error | Root Cause | Solution & Takeaway |
| :--- | :--- | :--- | :--- |
| **1. Missing Import in VS Code** | Pylance showed: `Import "flask" could not be resolved`. | `pip install` ran in terminal while `.venv` was inactive; Flask was installed in Windows global Python while VS Code was pointed at `.venv`. | Ran `.venv/Scripts/pip.exe install flask pytest` directly into the virtual environment. |
| **2. The Quick-Fix Illusion** | VS Code inserted `# pyright: reportMissingImports=false`. | Quick-fix muted the linter alert rather than solving the missing library. | Removed the comment; ensured real packages were installed in `.venv`. |
| **3. The 87-Package Bloat** | `requirements.txt` contained 87 libraries (OpenCV, Whisper, Playwright). | `pip freeze` was run while `.venv` was inactive, capturing the entire computer's Python libraries. | Activated `.venv` (`source .venv/Scripts/activate`) and re-froze, reducing dependencies to the clean 13 packages. |
| **4. Pytest Collection Import Error** | `ModuleNotFoundError: No module named 'hello'` when running `pytest`. | Standalone `pytest` ran from `tests/` without adding the root project directory to `sys.path`. | Added [pytest.ini](file:///C:/Users/Ibrah/OneDrive/Project/New%20folder/Career/flask-tutorial/pytest.ini) with `pythonpath = .` to automatically include project root. |
| **5. The `==` Comparison Typo** | Pytest failed with: `TypeError: list indices must be integers or slices, not str`. | Typo in `hello.py`: `return jsonify(number==number, square==number**2)`. The comparison `==` passed booleans to Flask, returning `[true, true]` instead of an object. | Replaced `==` with keyword assignment `=` (`number=number, square=number**2`). **Showcased the power of automated testing catching subtle logic bugs!** |
| **6. Leading Spaces in `.gitignore`** | `__pycache__/` appeared in `git status` despite being listed in `.gitignore`. | `.gitignore` lines had 4 leading spaces (`    __pycache__/`), which Git treated as literal folder names with whitespace. | Removed indentation; ran `git rm -r --cached tests/__pycache__` to remove tracked `.pyc` files from the index. |
| **7. Markdown Backtick Terminal Freeze** | Terminal stopped producing output after pasting ```` ```bash ````. | Backticks (`` ` ``) triggered command substitution in Bash, pausing the shell for closing characters and breaking stdout. | Pressed `Ctrl + C` and opened a clean terminal tab in VS Code. |

---

## 📂 4. Final Project Architecture

```text
Career/flask-tutorial/
├── .gitignore               # Ignores .venv/, __pycache__/, .pytest_cache/, *.pyc
├── .venv/                   # Isolated virtual environment (Python 3.14 + Flask + pytest)
├── hello.py                 # Core application routes (/, /health, /api/square, /api/cube)
├── pytest.ini               # Pytest configuration (pythonpath = .)
├── README.md                # Comprehensive documentation for GitHub
├── requirements.txt         # Pinned project dependencies (13 packages)
└── tests/
    └── test_hello.py        # Automated test suite (fixtures + 4 route tests)
```

---

## 📜 5. Verified Git Commit History

```text
* 8b99365 (HEAD -> main, origin/main) docs: add comprehensive readme with api documentation and test suite instructions
* 51c0f47 chore: untrack pycache files
* 2a89064 feat: implement /api/cube route with validation and tests
* 06c1391 chore: fix .gitignore indentation to properly ignore__pycache__
* 696c314 feat: initial flask api with health and square routes and pytest suite
```

*All 4 test cases verified passing in **0.27s**.*
