# Simple Flask API

A minimal Flask API with two endpoints:

- `GET /` — returns `Hello World`
- `GET /health` — returns HTTP 200 (status only)

## Quick Start

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   python app/main.py
   ```
4. Test endpoints:
   ```bash
   curl http://localhost:5000/
   curl -v http://localhost:5000/health
   ```

## Project Structure

```
.
├── app/
│   └── main.py          # Flask application entry point
├── tests/
│   └── test_app.py      # Basic unit tests
├── requirements.txt      # Python dependencies
├── Dockerfile            # Container build definition
├── .dockerignore         # Files to exclude from Docker build
├── .gitignore            # Files to ignore in Git
└── README.md             # This file
```

## Running Tests

```bash
pip install pytest
pytest tests/
```

## Docker

Build and run:
```bash
docker build -t flask-hello-world .
docker run -p 5000:5000 flask-hello-world
```