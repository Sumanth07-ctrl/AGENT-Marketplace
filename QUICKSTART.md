# 🚀 Quick Start Guide - Agent Marketplace

Get your Agent Marketplace up and running in 5 minutes!

---

## ⚡ Super Quick Start (3 Commands)

```bash
# 1. Clone or download the project
cd agent-marketplace

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Open browser: `http://127.0.0.1:5000` 🎉

---

## 📋 Step-by-Step Setup

### Step 1: Check Prerequisites

```bash
# Check Python version (need 3.7+)
python --version
# or
python3 --version

# Check pip
pip --version
```

If you don't have Python, download it from [python.org](https://www.python.org/downloads/)

---

### Step 2: Navigate to Project

```bash
# If you cloned from GitHub:
cd agent-marketplace

# If you downloaded as ZIP:
# 1. Extract the ZIP file
# 2. Open terminal/command prompt
# 3. Navigate to the extracted folder
cd path/to/agent-marketplace
```

---

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**What's being installed:**
- Flask (web framework)
- Werkzeug (WSGI utilities)
- Jinja2 (template engine)

---

### Step 4: (Optional) Add Sample Data

```bash
python seed_data.py
```

This will add 10 sample agents to your database.

---

### Step 5: Run the Application

```bash
python app.py
```

You should see:
```
✅ Database initialized successfully!
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

---

### Step 6: Open in Browser

Navigate to: **http://127.0.0.1:5000**

---

## 🎯 What to Try First

### 1. Register Your First Agent

1. Click "Register New Agent"
2. Fill in:
   - **Name:** "My First Agent"
   - **Type:** Select "Text Summarizer"
   - **Description:** "My test agent"
3. Click "Register Agent"

### 2. View All Agents

1. Click "View All Agents"
2. See your registered agent

### 3. Run an Agent

1. Click "Run Agent" on any agent
2. Enter some text:
   ```
   Artificial Intelligence is revolutionizing technology. 
   Machine learning enables computers to learn from data. 
   Deep learning uses neural networks with multiple layers. 
   Natural language processing helps computers understand human language.
   ```
3. Click "Run Agent"
4. See the results!

---

## 🔧 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'flask'"

**Solution:**
```bash
pip install -r requirements.txt
```

---

### Problem: "Port 5000 already in use"

**Solution 1:** Kill the process using port 5000

**Solution 2:** Use a different port
```bash
# Modify app.py last line to:
app.run(debug=True, host='0.0.0.0', port=8000)

# Then visit: http://127.0.0.1:8000
```

---

### Problem: "Database is locked"

**Solution:** Close any database browser tools and restart
```bash
rm agents.db
python app.py
```

---

### Problem: "Templates not found"

**Solution:** Make sure you're in the project root directory
```bash
# Check current directory
ls

# You should see:
# app.py, database.py, templates/, static/, etc.
```

---

## 🧪 Testing the API

### Test with curl (Terminal)

```bash
# Get all agents
curl http://localhost:5000/api/agents

# Run an agent (replace ID with actual agent ID)
curl -X POST http://localhost:5000/api/run/1 \
  -H "Content-Type: application/json" \
  -d '{"input_text": "This is a test message"}'
```

### Test with Python

```python
import requests

# Get all agents
response = requests.get('http://localhost:5000/api/agents')
print(response.json())

# Run an agent
response = requests.post(
    'http://localhost:5000/api/run/1',
    json={'input_text': 'Hello, this is a test!'}
)
print(response.json())
```

---

## 🎓 Understanding the Agent Types

### 1. Text Summarizer
- **Input:** Long text, articles, documents
- **Output:** Condensed summary (first 3 sentences)
- **Use Case:** Quickly understand long content

### 2. Sentiment Analyzer
- **Input:** Any text (reviews, feedback, comments)
- **Output:** Positive/Negative/Neutral + confidence score
- **Use Case:** Analyze customer feedback, reviews

### 3. Keyword Extractor
- **Input:** Any text document
- **Output:** Top 10 most frequent important words
- **Use Case:** SEO, document indexing, content analysis

### 4. Language Detector
- **Input:** Text in any language
- **Output:** Detected language
- **Use Case:** Multi-language content routing

### 5. Text Cleaner
- **Input:** Messy text with special characters
- **Output:** Cleaned, normalized text
- **Use Case:** Data preprocessing, text normalization

### 6. FAQ/QA Bot
- **Input:** Questions about AI, ML, Python, Flask
- **Output:** Answers from knowledge base
- **Use Case:** Customer support, documentation

---

## 📊 Project Files Overview

```
agent-marketplace/
├── app.py              ← Main application (Flask routes)
├── database.py         ← Database operations
├── requirements.txt    ← Python packages
├── seed_data.py       ← Sample data loader
├── templates/         ← HTML files
│   ├── base.html
│   ├── index.html
│   ├── register.html
│   └── run_agent.html
└── static/
    └── style.css      ← Styling
```

---

## 🎨 Customization Tips

### Change Colors

Edit `static/style.css`:
```css
:root {
    --primary-color: #4F46E5;  /* Change this! */
    --primary-hover: #4338CA;   /* And this! */
}
```

### Add New Agent Type

1. Open `app.py`
2. Add to `process_agent()` function:
```python
elif agent_type == "Your New Type":
    return your_custom_function(input_text)
```
3. Create your function:
```python
def your_custom_function(text):
    # Your logic here
    return "Result: " + text
```
4. Update `templates/register.html` to add the option

---

## 📞 Need Help?

1. Check the main [README.md](README.md)
2. Check [Troubleshooting](#-troubleshooting) section above
3. Review error messages carefully
4. Make sure all files are in place

---

## 🎉 You're Ready!

Start building amazing agent-based applications!

**Next Steps:**
- Try all 6 agent types
- Register your own custom agents
- Explore the API endpoints
- Customize the UI
- Deploy to production (Heroku, AWS, etc.)

---

**Happy Coding! 🚀**
