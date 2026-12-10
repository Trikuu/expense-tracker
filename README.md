# Expense Tracker

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Chart.js](https://img.shields.io/badge/Chart.js-4.4-FF6384?style=for-the-badge&logo=chart.js&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)

</div>

---

## Overview

**Expense Tracker** is a clean, visual personal finance dashboard built with **Flask**, **SQLite**, and **Chart.js**. Track daily expenses by category, visualize spending patterns with interactive charts, and compare month-over-month trends — all in a modern dark-themed interface.

---

## Features

### Core Functionality
| Feature | Description |
|:---|:---|
| **Add Expenses** | Date, category, amount, optional note |
| **Delete Expenses** | One-click removal with confirmation |
| **Category Management** | Predefined: Food, Travel, Books, Shopping, Entertainment, Other |
| **SQLite Storage** | Auto-schema creation, parameterized queries |

### Analytics & Visualizations
| Visualization | Implementation |
|:---|:---|
| **Pie Chart** | Expenses by category (Chart.js doughnut) |
| **Bar Chart** | Monthly expense trends (Chart.js bar) |
| **Month Comparison** | Current vs previous month with % change |
| **Dashboard Stats** | Total expenses, category count, entry count |

### Technical Highlights
- **Server-side rendering** with Jinja2 templates
- **Client-side charts** with Chart.js (CDN)
- **Responsive design** — mobile-friendly dark theme
- **Zero external DB dependency** — SQLite file-based

---

## Architecture

```mermaid
graph TB
    subgraph Client["🌐 Browser"]
        HTML["index.html (Jinja2)"]
        CSS["style.css"]
        ChartJS["Chart.js v4 (CDN)"]
    end

    subgraph Server["🐍 Flask App"]
        Routes["app.py Routes"]
        DB["database.py\n(SQLite Helpers)"]
    end

    subgraph Data["💾 Storage"]
        SQLite[(expenses.db)]
    end

    HTML -->|HTTP| Routes
    Routes --> DB
    DB -->|SQL| SQLite
    Routes -->|JSON Data| HTML
    HTML --> ChartJS
```

### Request Flow

```mermaid
sequenceDiagram
    participant User
    participant Browser
    participant Flask as Flask App
    participant DB as SQLite

    User->>Browser: Opens Dashboard
    Browser->>Flask: GET /
    Flask->>DB: SELECT * FROM expenses
    DB-->>Flask: All expenses
    Flask->>DB: Aggregations (category, monthly)
    DB-->>Flask: Chart data
    Flask-->>Browser: Rendered HTML + JSON data
    Browser->>ChartJS: Initialize charts
    ChartJS-->>User: Interactive visualizations

    User->>Browser: Adds Expense
    Browser->>Flask: POST /add
    Flask->>DB: INSERT INTO expenses
    Flask-->>Browser: Redirect /
```

---

## Project Structure

```
expense-tracker/
├── app.py                 # Main Flask application
├── database.py            # SQLite helper functions
├── main.py                # Alternative entry point
├── expenses.db            # SQLite database (auto-created)
├── index.html             # Jinja2 template (dashboard)
├── style.css              # Dark theme styles
├── requirements.txt       # Python dependencies
├── .gitignore             # Excludes expenses.db
└── README.md
```

---

## Database Schema

```sql
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT NOT NULL,           -- ISO format: YYYY-MM-DD
    category TEXT NOT NULL,       -- Food, Travel, Books, Shopping, Entertainment, Other
    amount REAL NOT NULL,         -- Decimal amount in INR
    note TEXT                     -- Optional description
);

-- Indexes for common queries
CREATE INDEX idx_expenses_date ON expenses(date);
CREATE INDEX idx_expenses_category ON expenses(category);
```

---

## API Endpoints

| Method | Endpoint | Description | Response |
|:---|:---|:---|:---|
| `GET` | `/` | Dashboard with charts & stats | HTML |
| `POST` | `/add` | Add new expense | Redirect `/` |
| `GET` | `/delete/<id>` | Delete expense by ID | Redirect `/` |

---

## Getting Started

### Prerequisites

- **Python** 3.10+
- **pip** (Python package manager)

### Installation

```bash
# 1. Clone repository
git clone https://github.com/Trikuu/expense-tracker.git
cd expense-tracker

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
# Or manually: pip install flask chart.js

# 4. Run application
python app.py
# Or: flask --app app run --debug
```

Visit `http://localhost:5000`

### Dependencies

```txt
# requirements.txt
flask>=3.0.0
# chart.js loaded via CDN in template
```

---

## Configuration

No configuration file needed. The app auto-creates `expenses.db` on first run.

### Customization Options

Edit `app.py` to modify:
```python
# Categories (update both Python and HTML template)
CATEGORIES = ["Food", "Travel", "Books", "Shopping", "Entertainment", "Other"]

# Database path
DATABASE = "expenses.db"

# Port
app.run(debug=True, port=5000)
```

---

## Screenshots

### Dashboard Overview
```
┌─────────────────────────────────────────────────────────────┐
│  💰 EXPENSE TRACKER                                          │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐            │
│  │  TOTAL      │ │ CATEGORIES  │ │  ENTRIES    │            │
│  │  ₹12,450    │ │     5       │ │     23      │            │
│  └─────────────┘ └─────────────┘ └─────────────┘            │
├─────────────────────────────────────────────────────────────┤
│  📊 THIS MONTH vs LAST MONTH                                │
│  ┌──────────────────┐ ┌──────────────────┐                  │
│  │  THIS MONTH      │ │  LAST MONTH      │                  │
│  │  ₹5,200          │ │  ₹4,800          │                  │
│  │  ▲ +8.33%        │ │                  │                  │
│  └──────────────────┘ └──────────────────┘                  │
├─────────────────────────────────────────────────────────────┤
│  ➕ ADD EXPENSE                                             │
│  [Date] [Category ▼] [Amount] [Note] [Add]                 │
├─────────────────────────────────────────────────────────────┤
│  📈 CHARTS                                                  │
│  ┌─────────────────────┐ ┌─────────────────────┐           │
│  │   PIE: By Category  │ │   BAR: Monthly      │           │
│  │   Food: 35%         │ │   Jan: 4.2k         │           │
│  │   Travel: 25%       │ │   Feb: 3.8k         │           │
│  │   Shopping: 20%     │ │   Mar: 5.2k         │           │
│  └─────────────────────┘ └─────────────────────┘           │
├─────────────────────────────────────────────────────────────┤
│  📋 EXPENSE HISTORY                                         │
│  | Date       | Category   | Amount | Note      | Delete |  │
│  | 2024-01-15 | Food       | 250    | Lunch     |   🗑️   |  │
│  | 2024-01-14 | Travel     | 150    | Bus fare  |   🗑️   |  │
└─────────────────────────────────────────────────────────────┘
```

---

## Code Walkthrough

### `app.py` — Main Application

```python
# Key components:
1. create_db()          # Auto-creates expenses table
2. index()              # Dashboard with all aggregations
3. add()                # POST /add - Insert expense
4. delete(id)           # GET /delete/<id> - Remove expense

# Aggregations performed:
- Total sum
- Category breakdown (GROUP BY category)
- Monthly trends (GROUP BY strftime('%Y-%m', date))
- Month-over-month comparison
```

### `database.py` — Database Helper

```python
def create_db():
    """Initialize SQLite database with expenses table."""
    conn = sqlite3.connect("expenses.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT, category TEXT, amount REAL, note TEXT
        )
    """)
    conn.commit()
    conn.close()
```

### `index.html` — Template (Jinja2 + Chart.js)

```html
<!-- Chart.js integration -->
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

<!-- Pie Chart: Category Breakdown -->
<canvas id="categoryChart"></canvas>
<script>
new Chart(ctx, {
    type: 'doughnut',
    data: { labels: {{ categories|tojson }}, datasets: [{ data: {{ amounts|tojson }} }] }
});
</script>

<!-- Bar Chart: Monthly Trends -->
<canvas id="monthlyChart"></canvas>
<script>
new Chart(ctx, {
    type: 'bar',
    data: { labels: {{ months|tojson }}, datasets: [{ data: {{ monthly_amounts|tojson }} }] }
});
</script>
```

### `style.css` — Dark Theme

```css
:root {
    --bg: #1f2937;           /* Slate 900 */
    --card: #374151;         /* Slate 700 */
    --accent: #01ff5e;       /* Green 400 */
    --danger: #f10303;       /* Red 500 */
    --primary: #2563eb;      /* Blue 600 */
}

.card:hover { transform: scale(1.05); }
.chart-box:hover { background: #2974db; }
```

---

## Deployment

### Render / Heroku
```bash
# Procfile
web: gunicorn app:app --bind 0.0.0.0:$PORT

# Note: SQLite not suitable for multi-instance deployments
# Migrate to PostgreSQL for production scaling
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:5000"]
```

### VPS (systemd)
```ini
[Unit]
Description=Expense Tracker
After=network.target

[Service]
Type=simple
User=expense
WorkingDirectory=/opt/expense-tracker
ExecStart=/opt/expense-tracker/venv/bin/gunicorn app:app --bind 0.0.0.0:5000
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

---

## Roadmap

- [ ] **PostgreSQL Migration** — Production-ready database
- [ ] **User Authentication** — Multi-user support with sessions
- [ ] **Budget Alerts** — Monthly limits with notifications
- [ ] **Export Data** — CSV/PDF export functionality
- [ ] **Recurring Expenses** — Auto-add subscriptions
- [ ] **Category Customization** — User-defined categories
- [ ] **API Endpoints** — REST API for mobile app
- [ ] **Docker Compose** — Full stack with Nginx
- [ ] **Tests** — Pytest coverage for routes & DB
- [ ] **CI/CD** — GitHub Actions pipeline

---

## Known Issues

| Issue | Severity | Fix |
|:---|:---|:---|
| `expenses.db` committed to git | 🔴 Critical | **Add to .gitignore** |
| No user isolation | 🟠 High | Add authentication |
| SQLite concurrency limits | 🟡 Medium | Migrate to PostgreSQL |
| No input sanitization display | 🟡 Medium | Ensure Jinja2 escaping |
| Single currency (INR) | 🟢 Low | Add multi-currency support |

---

## Security Fixes Needed

```bash
# 1. Add .gitignore (CRITICAL)
echo "expenses.db" >> .gitignore
echo "*.db" >> .gitignore
echo "*.sqlite*" >> .gitignore
echo "__pycache__/" >> .gitignore
echo ".venv/" >> .gitignore
echo "venv/" >> .gitignore

# 2. Remove committed database
git rm --cached expenses.db
git commit -m "chore: remove database from tracking"
```

---

## Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/budget-alerts`
3. Commit changes: `git commit -m 'feat: add monthly budget alerts'`
4. Push branch: `git push origin feature/budget-alerts`
5. Open a Pull Request

### Code Style
```bash
# Format
black app.py database.py

# Lint
ruff check .
```

---

## License

MIT License — See [LICENSE](LICENSE) for details.

---

## Author

**Trikuu** — Full-Stack Developer

- GitHub: [@Trikuu](https://github.com/Trikuu)
- LinkedIn: [Your Profile](https://www.linkedin.com/in/)

---

<div align="center">
  <sub>Track smarter, spend wiser. 💸</sub>
  <br />
  <sub>⭐ Star if this helps manage your finances!</sub>
</div>