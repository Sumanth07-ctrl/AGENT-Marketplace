# 🤖 Agent Marketplace

A Flask-based mini project that allows users to register, view, run, and manage simple AI-style agents such as text summarizers, sentiment analyzers, and keyword extractors.

---

## 🎯 Track Chosen + Why

**Track: Backend Development (Track D - Marketplace)**

I chose the backend development track because I wanted to focus on building robust server-side logic, implementing CRUD operations, and working with database management. Flask provides a lightweight yet powerful framework to demonstrate RESTful API design, data persistence with SQLite, and business logic implementation for AI agent management. This project showcases the ability to register agents with name/description/endpoint and invoke them with input to show responses - perfectly aligned with Track D requirements.

---

## ✨ Features Implemented

- [x] **Agent Registration** - Create new agents with name, type, and description
- [x] **Agent Listing** - View all available agents in an organized dashboard
- [x] **Agent Execution** - Run agents with custom input text and view results
- [x] **Soft Delete** - Safe deletion with `is_deleted` flag (data recovery possible)
- [x] **SQLite Database** - Persistent storage with proper schema design
- [x] **RESTful API** - JSON endpoints for programmatic access
- [x] **6 Agent Types** - Summarizer, Sentiment Analyzer, Keyword Extractor, Language Detector, Text Cleaner, FAQ Bot
- [x] **Responsive UI** - Clean, modern interface using HTML/CSS
- [x] **Error Handling** - Input validation and user-friendly error messages
- [x] **GitHub Actions CI** - Automated testing and validation pipeline
- [x] **Seed Data Script** - Easy population of sample agents

---

## 🛠 Tech Stack

### Backend
- **Python 3.x** - Core programming language
- **Flask 3.0.0** - Web framework for routing and API endpoints
- **SQLite** - Lightweight relational database

### Frontend
- **HTML5** - Structure and semantic markup
- **CSS3** - Styling with modern design patterns
- **Jinja2** - Template engine for dynamic content rendering

### DevOps
- **Git & GitHub** - Version control and collaboration
- **GitHub Actions** - CI/CD pipeline for automated testing
- **pip** - Python package management

---

## ▶️ How to Run Locally

### Prerequisites
```bash
# Ensure you have Python 3.7+ installed
python --version

# Ensure pip is installed
pip --version
```

### Installation Steps

```bash
# 1. Clone the repository
git clone https://github.com/YourUsername/agent-marketplace.git
cd agent-marketplace

# 2. (Optional) Create a virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Seed the database with sample data
python seed_data.py

# 5. Run the application
python app.py

# 6. Open your browser and visit:
# http://127.0.0.1:5000
```

The application will:
- Automatically create the SQLite database (`agents.db`)
- Initialize the database schema
- Start the Flask development server on port 5000

---

## 🔌 API Endpoints List

### Web Interface Routes

| Method | Endpoint | Description | Parameters |
|--------|----------|-------------|------------|
| `GET` | `/` | Home page | - |
| `GET` | `/register` | Agent registration form | - |
| `POST` | `/register` | Register a new agent | `name`, `type`, `description` |
| `GET` | `/agents` | View all active agents | - |
| `GET` | `/run/<agent_id>` | Show run agent form | `agent_id` (URL param) |
| `POST` | `/run/<agent_id>` | Execute agent with input | `agent_id` (URL), `input_text` (form) |
| `POST` | `/delete/<agent_id>` | Soft delete an agent | `agent_id` (URL param) |

### JSON API Endpoints

| Method | Endpoint | Description | Request Body | Response |
|--------|----------|-------------|--------------|----------|
| `GET` | `/api/agents` | Get all agents | - | `{"agents": [...], "count": N}` |
| `GET` | `/api/agents/<id>` | Get specific agent | - | `{"agent": {...}}` |
| `POST` | `/api/run/<id>` | Run an agent | `{"input_text": "..."}` | `{"output": "...", "agent_name": "..."}` |

### Example API Usage

```bash
# Get all agents
curl http://localhost:5000/api/agents

# Get specific agent
curl http://localhost:5000/api/agents/1

# Run an agent
curl -X POST http://localhost:5000/api/run/1 \
  -H "Content-Type: application/json" \
  -d '{"input_text": "This is amazing! I love this product."}'

# Response example:
{
  "agent_id": 1,
  "agent_name": "Sentiment Pro",
  "agent_type": "Sentiment Analyzer",
  "input": "This is amazing! I love this product.",
  "output": "Sentiment: Positive 😊\nConfidence Score: 80%\n..."
}
```

---

## 🗄️ Data Model

### Database Schema

#### **agents** table

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique identifier |
| `name` | TEXT | NOT NULL | Agent name (e.g., "Quick Summarizer") |
| `type` | TEXT | NOT NULL | Agent type/category |
| `description` | TEXT | NULL | Optional description |
| `is_deleted` | INTEGER | DEFAULT 0 | Soft delete flag (0=active, 1=deleted) |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Creation timestamp |

### SQL Schema

```sql
CREATE TABLE agents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    type TEXT NOT NULL,
    description TEXT,
    is_deleted INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Supported Agent Types

1. **Text Summarizer** - Condenses text into key sentences
2. **Sentiment Analyzer** - Detects emotional tone (Positive/Negative/Neutral)
3. **Keyword Extractor** - Extracts frequently occurring important words
4. **Language Detector** - Identifies the language of input text
5. **Text Cleaner** - Removes special characters and normalizes text
6. **FAQ/QA Bot** - Answers common questions about AI, ML, Python, Flask

---

## 🤖 AI Usage Log

### AI Tool Used
**ChatGPT (OpenAI GPT-4)**

### Detailed Usage

| Task | AI Contribution | Human Refinement |
|------|----------------|------------------|
| **Project Structure** | Suggested Flask app layout with templates/static folders | Reorganized for better modularity and maintainability |
| **Database Design** | Proposed basic schema with CRUD operations | Added soft delete (`is_deleted` flag) instead of hard delete for data safety |
| **Agent Logic** | Generated rule-based algorithms for 6 agent types | Enhanced algorithms with better pattern matching and edge case handling |
| **UI Templates** | Created basic HTML structure | Added responsive design, better UX, animations, and modern styling |
| **API Endpoints** | Suggested REST endpoint structure | Added comprehensive error handling and validation |
| **Documentation** | Provided initial README outline | Expanded with detailed API docs, examples, and troubleshooting |

### Example Prompts Used

```
1. "Create a Flask-based agent marketplace with CRUD operations using SQLite"
2. "Generate Python functions for text summarization, sentiment analysis, and keyword extraction"
3. "Design responsive HTML/CSS templates for agent registration and execution"
4. "Create a seed script to populate the database with sample agents"
```

### Human Modifications & Improvements

- **Soft Delete Implementation**: Replaced AI-suggested hard delete with soft delete using `is_deleted` flag
- **Enhanced Validation**: Added comprehensive input validation and error messages
- **API Endpoints**: Created additional JSON API endpoints for programmatic access
- **UI/UX Enhancements**: Improved styling with gradient backgrounds, card animations, and responsive design
- **Agent Logic**: Refined text processing algorithms with better accuracy
- **Security**: Added form CSRF protection considerations and input sanitization
- **Documentation**: Created comprehensive README with all sections properly structured

---

## 🔧 Trade-offs + Next Improvements

### Current Trade-offs

1. **Rule-Based AI**: Using simple rule-based algorithms instead of actual ML models
   - *Reason*: Keeps project lightweight, demonstrates backend capabilities without ML dependencies
   - *Impact*: Limited accuracy compared to real NLP models

2. **No Authentication**: Single-user system without login/auth
   - *Reason*: Focused on core CRUD operations and agent marketplace functionality
   - *Impact*: Not suitable for multi-tenant production use

3. **SQLite Database**: Using file-based database instead of PostgreSQL/MySQL
   - *Reason*: Simplicity, no server setup required
   - *Impact*: Limited scalability and concurrent access

4. **Synchronous Processing**: Agent execution blocks the request
   - *Reason*: Simpler implementation for demonstration purposes
   - *Impact*: Long-running tasks could timeout

### Next Improvements

- [ ] **Real ML Integration**: Replace rule-based logic with actual NLP models
  - Use transformers (BERT, GPT) for summarization
  - Integrate spaCy for advanced text processing
  - Add sentiment analysis using pre-trained models

- [ ] **User Authentication**: Implement JWT-based authentication
  - User registration and login
  - Agent ownership and permissions
  - API key generation for programmatic access

- [ ] **Async Task Queue**: Implement Celery + Redis
  - Asynchronous agent execution
  - Job queuing and status tracking
  - Email notifications on completion

- [ ] **Database Migration**: Upgrade to PostgreSQL
  - Better scalability and performance
  - Advanced querying capabilities
  - Proper transaction management

- [ ] **API Documentation**: Add Swagger/OpenAPI
  - Interactive API documentation
  - Request/response examples
  - API versioning

- [ ] **Rate Limiting**: Prevent API abuse
  - Per-user rate limits
  - Token bucket algorithm
  - Usage analytics

- [ ] **Agent Versioning**: Track agent changes
  - Version history
  - Rollback capabilities
  - A/B testing support

- [ ] **Cloud Deployment**: Deploy to production
  - AWS/Heroku deployment
  - CI/CD pipeline for auto-deployment
  - Load balancing and auto-scaling

- [ ] **Monitoring & Logging**: Production observability
  - Structured logging (ELK stack)
  - Performance monitoring (Prometheus)
  - Error tracking (Sentry)

- [ ] **Testing Suite**: Comprehensive testing
  - Unit tests for all functions
  - Integration tests for API endpoints
  - End-to-end tests for user flows

---

## 📦 Sample Data

### Seed Script Usage

```bash
# Add sample agents to database
python seed_data.py

# Clear all agents (use with caution)
python seed_data.py --clear
```

### Sample JSON Data

```json
{
  "agents": [
    {
      "id": 1,
      "name": "Quick Summarizer",
      "type": "Text Summarizer",
      "description": "Condenses long text into key points",
      "is_deleted": 0,
      "created_at": "2024-12-20 10:30:00"
    },
    {
      "id": 2,
      "name": "Sentiment Pro",
      "type": "Sentiment Analyzer",
      "description": "Analyzes emotional tone of text",
      "is_deleted": 0,
      "created_at": "2024-12-20 10:31:00"
    },
    {
      "id": 3,
      "name": "Keyword Master",
      "type": "Keyword Extractor",
      "description": "Extracts important keywords",
      "is_deleted": 0,
      "created_at": "2024-12-20 10:32:00"
    }
  ]
}
```

### Manual Data Insertion

```python
# Using Python
from database import create_agent

# Create agents programmatically
create_agent("My Summarizer", "Text Summarizer", "Custom summarization agent")
create_agent("Mood Analyzer", "Sentiment Analyzer", "Advanced mood detection")
```

---

## 📂 Project Structure

```
agent-marketplace/
│
├── app.py                      # Main Flask application
├── database.py                 # Database operations & queries
├── requirements.txt            # Python dependencies
├── seed_data.py               # Sample data population script
├── README.md                  # Project documentation
├── .gitignore                 # Git ignore rules
│
├── templates/                 # HTML templates (Jinja2)
│   ├── base.html             # Base layout template
│   ├── index.html            # Home page & agent list
│   ├── register.html         # Agent registration form
│   └── run_agent.html        # Agent execution page
│
├── static/                    # Static assets
│   └── style.css             # CSS styling
│
├── .github/
│   └── workflows/
│       └── ci.yml            # GitHub Actions CI pipeline
│
└── agents.db                  # SQLite database (created on first run)
```

---

## 🔄 CI Pipeline

This project includes a **GitHub Actions CI pipeline** that automatically:

- ✅ Runs on every `push` and `pull_request` to main branches
- ✅ Tests across multiple Python versions (3.8, 3.9, 3.10, 3.11)
- ✅ Installs all required dependencies
- ✅ Verifies project structure
- ✅ Tests database initialization
- ✅ Validates Python imports
- ✅ Checks code syntax

**Workflow file:** `.github/workflows/ci.yml`

---

## 🐛 Troubleshooting

### Common Issues

**Issue:** `ModuleNotFoundError: No module named 'flask'`
```bash
# Solution: Install dependencies
pip install -r requirements.txt
```

**Issue:** `sqlite3.OperationalError: table agents already exists`
```bash
# Solution: Delete the database and restart
rm agents.db
python app.py
```

**Issue:** `Port 5000 already in use`
```bash
# Solution: Run on a different port
flask run --port 8000
# Or modify app.py: app.run(port=8000)
```

**Issue:** Templates not found
```bash
# Solution: Ensure you're running from project root
cd agent-marketplace
python app.py
```

---

## 📸 Screenshots

### Home Page
![Home Page](screenshots/home.png)

### Register Agent
![Register Agent](screenshots/register.png)

### Agent List
![Agent List](screenshots/Available-agents.png)

### Agent Types
![Agent Types](screenshots/Agent-types.png)

### Run Agent
![Run Agent](screenshots/run-agent.png)

---

## 📝 Testing

### Manual Testing Checklist

- [ ] Register a new agent
- [ ] View all agents
- [ ] Run each agent type with sample input
- [ ] Delete an agent
- [ ] Verify soft delete (agent not visible but exists in DB)
- [ ] Test API endpoints with curl/Postman
- [ ] Test form validation
- [ ] Test error handling

### API Testing Examples

```bash
# Test agent registration via API (if implemented)
curl -X POST http://localhost:5000/api/agents \
  -H "Content-Type: application/json" \
  -d '{
    "name": "API Test Agent",
    "type": "Text Summarizer",
    "description": "Created via API"
  }'

# Test agent execution
curl -X POST http://localhost:5000/api/run/1 \
  -H "Content-Type: application/json" \
  -d '{
    "input_text": "Artificial Intelligence is transforming the world. Machine learning enables computers to learn from data. Deep learning uses neural networks with multiple layers."
  }'
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is open source and available for educational purposes.

---

## 👨‍💻 Author

**Magbul Basha**

- 🎓 **Mini Project**: Agent Marketplace  
- 🔗 **GitHub Profile**: [@MagbulBasha2](https://github.com/MagbulBasha2)  
- 📁 **Source Code**: [agent-marketplace](https://github.com/MagbulBasha2/agent-marketplace)  
- 🌐 **Live Demo**: https://web-production-76aa.up.railway.app/agents


---

## 🙏 Acknowledgments

- Flask documentation for comprehensive guides
- SQLite for lightweight database solution
- GitHub Actions for CI/CD automation
- ChatGPT for initial code scaffolding and suggestions

---

