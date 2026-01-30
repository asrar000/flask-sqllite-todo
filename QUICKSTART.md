# Quick Start Guide

## 3 Steps to Run

```bash
# 1. Create & activate virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run!
python run.py
```

Access at: http://localhost:5000

## Test API

```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"My First Task"}'

curl http://localhost:5000/api/tasks
```

Done! 🎉
