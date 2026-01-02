from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from database import init_db, get_all_agents, create_agent, get_agent_by_id, soft_delete_agent
import re

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'

# Initialize database on startup
init_db()

# Agent processing functions
def process_agent(agent_type, input_text):
    """
    Process input text based on agent type
    Returns the result of the agent's operation
    """
    if not input_text or input_text.strip() == "":
        return "Error: Input text cannot be empty"
    
    if agent_type == "Text Summarizer":
        return summarize_text(input_text)
    elif agent_type == "Sentiment Analyzer":
        return analyze_sentiment(input_text)
    elif agent_type == "Keyword Extractor":
        return extract_keywords(input_text)
    elif agent_type == "Language Detector":
        return detect_language(input_text)
    elif agent_type == "Text Cleaner":
        return clean_text(input_text)
    elif agent_type == "FAQ/QA Bot":
        return answer_question(input_text)
    else:
        return "Error: Unknown agent type"

def summarize_text(text):
    """Summarize text by taking first 3 sentences"""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    summary = '. '.join(sentences[:3])
    if summary:
        summary += '.'
    return f"Summary: {summary}\n\nOriginal length: {len(text)} characters\nSummary length: {len(summary)} characters"

def analyze_sentiment(text):
    """Analyze sentiment using simple keyword matching"""
    text_lower = text.lower()
    
    positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic', 
                     'happy', 'joy', 'love', 'best', 'awesome', 'perfect', 'brilliant']
    negative_words = ['bad', 'terrible', 'awful', 'horrible', 'worst', 'hate', 'sad', 
                     'angry', 'disappoint', 'poor', 'wrong', 'fail', 'unfortunately']
    
    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)
    
    if positive_count > negative_count:
        sentiment = "Positive 😊"
        score = min(100, (positive_count - negative_count) * 20 + 60)
    elif negative_count > positive_count:
        sentiment = "Negative 😞"
        score = max(0, 40 - (negative_count - positive_count) * 20)
    else:
        sentiment = "Neutral 😐"
        score = 50
    
    return f"Sentiment: {sentiment}\nConfidence Score: {score}%\nPositive indicators: {positive_count}\nNegative indicators: {negative_count}"

def extract_keywords(text):
    """Extract keywords by finding words that appear multiple times"""
    # Remove common stop words
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
                  'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be',
                  'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'this',
                  'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they'}
    
    # Extract words and count frequency
    words = re.findall(r'\b[a-z]{3,}\b', text.lower())
    word_freq = {}
    for word in words:
        if word not in stop_words:
            word_freq[word] = word_freq.get(word, 0) + 1
    
    # Sort by frequency
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    top_keywords = sorted_words[:10]
    
    result = "Top Keywords:\n"
    for i, (word, freq) in enumerate(top_keywords, 1):
        result += f"{i}. {word} (appears {freq} times)\n"
    
    return result if top_keywords else "No significant keywords found."

def detect_language(text):
    """Detect language using simple character pattern matching"""
    # Simple heuristic-based language detection
    if re.search(r'[\u0600-\u06FF]', text):
        return "Language: Arabic 🇸🇦"
    elif re.search(r'[\u4E00-\u9FFF]', text):
        return "Language: Chinese 🇨🇳"
    elif re.search(r'[\u0900-\u097F]', text):
        return "Language: Hindi 🇮🇳"
    elif re.search(r'[\u0400-\u04FF]', text):
        return "Language: Russian 🇷🇺"
    elif re.search(r'[\u3040-\u309F\u30A0-\u30FF]', text):
        return "Language: Japanese 🇯🇵"
    elif re.search(r'[\uAC00-\uD7AF]', text):
        return "Language: Korean 🇰🇷"
    else:
        # Check for common English patterns
        english_words = ['the', 'and', 'is', 'to', 'of', 'a', 'in', 'that', 'it', 'for']
        text_lower = text.lower()
        english_count = sum(1 for word in english_words if f' {word} ' in f' {text_lower} ')
        
        if english_count >= 2:
            return "Language: English 🇬🇧\nConfidence: High"
        else:
            return "Language: English (assumed) 🇬🇧\nConfidence: Medium\nNote: Could also be another Latin-based language"

def clean_text(text):
    """Clean text by removing special characters and extra whitespace"""
    # Original text stats
    original_length = len(text)
    
    # Remove special characters (keep alphanumeric and basic punctuation)
    cleaned = re.sub(r'[^a-zA-Z0-9\s.,!?;:\-\'\"()]', '', text)
    
    # Remove extra whitespace
    cleaned = re.sub(r'\s+', ' ', cleaned)
    cleaned = cleaned.strip()
    
    # Remove multiple punctuation
    cleaned = re.sub(r'([.,!?;:]){2,}', r'\1', cleaned)
    
    removed_chars = original_length - len(cleaned)
    
    return f"Cleaned Text:\n{cleaned}\n\n---\nOriginal length: {original_length} characters\nCleaned length: {len(cleaned)} characters\nRemoved: {removed_chars} characters"

def answer_question(question):
    """Simple FAQ/QA bot with predefined answers"""
    question_lower = question.lower()
    
    # FAQ database
    faqs = {
        'hello': "Hello! I'm the FAQ Bot. How can I help you today?",
        'hi': "Hi there! What would you like to know?",
        'how are you': "I'm doing great! Thanks for asking. How can I assist you?",
        'what is ai': "AI (Artificial Intelligence) is the simulation of human intelligence by machines, enabling them to learn, reason, and solve problems.",
        'what is machine learning': "Machine Learning is a subset of AI that enables systems to learn and improve from experience without being explicitly programmed.",
        'what is python': "Python is a high-level, interpreted programming language known for its simplicity and versatility. It's widely used in web development, data science, and AI.",
        'what is flask': "Flask is a lightweight web framework for Python. It's designed to make getting started quick and easy, with the ability to scale up to complex applications.",
        'who created you': "I'm a simple rule-based agent created as part of the Agent Marketplace demo project.",
        'what can you do': "I can answer frequently asked questions about AI, programming, and general topics. Try asking me about AI, Python, or Flask!",
        'help': "Available topics: AI, Machine Learning, Python, Flask. Just ask me a question!",
    }
    
    # Check for matching FAQ
    for key, answer in faqs.items():
        if key in question_lower:
            return f"Q: {question}\n\nA: {answer}"
    
    # Default response
    return f"Q: {question}\n\nA: I don't have a specific answer for that question. Try asking about: AI, Machine Learning, Python, Flask, or say 'hello'!\n\nAvailable commands: 'help' for more information."


# Routes
@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Register a new agent"""
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        agent_type = request.form.get('type', '').strip()
        description = request.form.get('description', '').strip()
        
        # Validation
        if not name or not agent_type:
            flash('Name and Type are required fields!', 'error')
            return render_template('register.html')
        
        # Create agent
        success = create_agent(name, agent_type, description)
        
        if success:
            flash(f'Agent "{name}" registered successfully!', 'success')
            return redirect(url_for('agents'))
        else:
            flash('Failed to register agent. Please try again.', 'error')
    
    return render_template('register.html')

@app.route('/agents')
def agents():
    """View all active agents"""
    all_agents = get_all_agents()
    return render_template('index.html', agents=all_agents, show_agents=True)

@app.route('/run/<int:agent_id>', methods=['GET', 'POST'])
def run_agent(agent_id):
    """Run an agent with input"""
    agent = get_agent_by_id(agent_id)
    
    if not agent:
        flash('Agent not found!', 'error')
        return redirect(url_for('agents'))
    
    if request.method == 'POST':
        input_text = request.form.get('input_text', '').strip()
        
        if not input_text:
            flash('Please provide input text!', 'error')
            return render_template('run_agent.html', agent=agent)
        
        # Process the agent
        result = process_agent(agent['type'], input_text)
        
        return render_template('run_agent.html', agent=agent, result=result, input_text=input_text)
    
    return render_template('run_agent.html', agent=agent)

@app.route('/delete/<int:agent_id>', methods=['POST'])
def delete_agent(agent_id):
    """Soft delete an agent"""
    agent = get_agent_by_id(agent_id)
    
    if not agent:
        flash('Agent not found!', 'error')
        return redirect(url_for('agents'))
    
    success = soft_delete_agent(agent_id)
    
    if success:
        flash(f'Agent "{agent["name"]}" deleted successfully!', 'success')
    else:
        flash('Failed to delete agent.', 'error')
    
    return redirect(url_for('agents'))

# API Endpoints (for programmatic access)
@app.route('/api/agents', methods=['GET'])
def api_get_agents():
    """API: Get all agents"""
    agents = get_all_agents()
    return jsonify({'agents': agents, 'count': len(agents)})

@app.route('/api/agents/<int:agent_id>', methods=['GET'])
def api_get_agent(agent_id):
    """API: Get specific agent"""
    agent = get_agent_by_id(agent_id)
    if agent:
        return jsonify({'agent': agent})
    return jsonify({'error': 'Agent not found'}), 404

@app.route('/api/run/<int:agent_id>', methods=['POST'])
def api_run_agent(agent_id):
    """API: Run an agent"""
    agent = get_agent_by_id(agent_id)
    
    if not agent:
        return jsonify({'error': 'Agent not found'}), 404
    
    data = request.get_json()
    input_text = data.get('input_text', '').strip() if data else ''
    
    if not input_text:
        return jsonify({'error': 'input_text is required'}), 400
    
    result = process_agent(agent['type'], input_text)
    
    return jsonify({
        'agent_id': agent_id,
        'agent_name': agent['name'],
        'agent_type': agent['type'],
        'input': input_text,
        'output': result
    })

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
