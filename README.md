# Flask Task Manager API + UI (SQLite - No Docker!)

A complete Flask application for managing tasks with REST API and web interface using **SQLite** database.

## Features

- ✅ Full REST API with JSON responses
- 🎨 Beautiful web interface with Flexbox-only CSS
- 🗄️ SQLite database (no Docker, no PostgreSQL!)
- 🔍 Filter and search tasks
- 📅 Due date tracking
- ✨ Clean, modular code structure
- 📝 Comprehensive logging
- 📱 Fully responsive flexbox layout
- 🚀 Zero external dependencies - Just Python and Flask!

## Quick Start (3 Steps!)

### Step 1: Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python run.py
```

Access at: **http://localhost:5000**

## API Endpoints

- `POST /api/tasks` - Create task
- `GET /api/tasks` - List tasks (filter: ?status=todo, search: ?q=text)
- `GET /api/tasks/<id>` - Get single task
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task

## Testing

```bash
# Create task
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title":"Test Task","description":"Testing"}'

# Get all tasks
curl http://localhost:5000/api/tasks
```

## Database

- Location: `data/tasks.db` (auto-created)
- View: `sqlite3 data/tasks.db`
- Backup: `cp data/tasks.db backup.db`

## Project Structure

```
flask-task-manager/
├── app/              # Application code
├── templates/        # HTML templates
├── static/css/       # Flexbox CSS
├── data/            # SQLite database
├── run.py           # Entry point
└── requirements.txt # Dependencies
```

---

**Built with Flask, SQLite, and Pure Flexbox CSS**
**No Docker. No Containers. Just Python!** 🚀
