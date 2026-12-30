# Problem Solving

This repository contains my solutions to problem sets from the **Chatoor** platform.

## Solutions

| File | Description | Tech |
| --- | --- | --- |
| [`short_url.py`](short_url.py) | In-memory URL shortener API with `POST /shorten` and `GET /{short_code}` redirect endpoints | Python, FastAPI, Pydantic |

## Getting Started

Make sure you have Python installed and your virtual environment activated, then install the required dependencies if needed:

```bash
pip install fastapi uvicorn
```

Interactive API docs will be available at `http://127.0.0.1:8000/docs`.

## Notes

- Solutions are kept simple and focused on each challenge's requirements (e.g., using in-memory storage where a database isn't needed).
- New solutions will be added here as I work through more Chatoor problem sets.

