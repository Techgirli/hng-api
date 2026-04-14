# My HNG Stage 1 API

This is a REST API built with Python/Flask.

## How to Run Locally

```bash
git clone https://github.com/Techgirli/hng-api
cd hng-api
python3 -m venv venv
source venv/bin/activate
pip install flask gunicorn
flask run --port=5000
```

## Endpoints

| Endpoint | Method | Response |
|---|---|---|
| `/` | GET | `{"message": "API is running"}` |
| `/health` | GET | `{"message": "healthy"}` |
| `/me` | GET | `{"name": "...", "email": "...", "github": "..."}` |

## Live URL

https://miracledtechgirli.duckdns.org
