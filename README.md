# FastAPI Clean Architecture Hello World

This is a clean, scalable FastAPI project structure.

## Structure

```
.
├── .env                    # Environment variables
├── requirements.txt        # Project dependencies
├── app/
│   ├── main.py             # App entry point
│   ├── core/
│   │   └── config.py       # Pydantic settings
│   └── api/
│       └── endpoints/
│           └── hello.py    # Hello World endpoint
└── test_main.py            # Test script
```

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the server:
   ```bash
   uvicorn app.main:app --reload
   ```

3. Test the API:
   - Open http://127.0.0.1:8000/docs
   - Or run tests: `pytest`