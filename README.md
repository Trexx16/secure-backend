# Secure AI Study Backend

FastAPI backend with registration, JWT login and private conversations.

## Setup (Windows PowerShell)
```
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
Create a `.env` file with `SECRET_KEY=` followed by the output of:
```
python -c "import secrets; print(secrets.token_hex(32))"
```

## Run and test
```
python -m uvicorn app.main:app --reload
python -m pytest -v
```
Swagger UI: http://127.0.0.1:8000/docs

See [the security report](docs/security-persistence-report.md).