import sqlite3
from datetime import datetime

DATABASE_NAME = 'agents.db'

def get_db_connection():
    """Create a database connection"""
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row  # This enables column access by name
    return conn

def init_db():
    """Initialize the database with the agents table"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create agents table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS agents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            type TEXT NOT NULL,
            description TEXT,
            is_deleted INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database initialized successfully!")

def create_agent(name, agent_type, description=None):
    """Create a new agent"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO agents (name, type, description)
            VALUES (?, ?, ?)
        ''', (name, agent_type, description))
        
        conn.commit()
        agent_id = cursor.lastrowid
        conn.close()
        
        print(f"✅ Agent created successfully with ID: {agent_id}")
        return True
    except Exception as e:
        print(f"❌ Error creating agent: {e}")
        return False

def get_all_agents():
    """Get all active agents (not deleted)"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, type, description, created_at
            FROM agents
            WHERE is_deleted = 0
            ORDER BY created_at DESC
        ''')
        
        agents = []
        for row in cursor.fetchall():
            agents.append({
                'id': row['id'],
                'name': row['name'],
                'type': row['type'],
                'description': row['description'],
                'created_at': row['created_at']
            })
        
        conn.close()
        return agents
    except Exception as e:
        print(f"❌ Error fetching agents: {e}")
        return []

def get_agent_by_id(agent_id):
    """Get a specific agent by ID"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, type, description, created_at
            FROM agents
            WHERE id = ? AND is_deleted = 0
        ''', (agent_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'id': row['id'],
                'name': row['name'],
                'type': row['type'],
                'description': row['description'],
                'created_at': row['created_at']
            }
        return None
    except Exception as e:
        print(f"❌ Error fetching agent: {e}")
        return None

def soft_delete_agent(agent_id):
    """Soft delete an agent (mark as deleted)"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE agents
            SET is_deleted = 1
            WHERE id = ?
        ''', (agent_id,))
        
        conn.commit()
        conn.close()
        
        print(f"✅ Agent {agent_id} deleted successfully (soft delete)")
        return True
    except Exception as e:
        print(f"❌ Error deleting agent: {e}")
        return False

def get_deleted_agents():
    """Get all deleted agents (for admin purposes)"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, name, type, description, created_at
            FROM agents
            WHERE is_deleted = 1
            ORDER BY created_at DESC
        ''')
        
        agents = []
        for row in cursor.fetchall():
            agents.append({
                'id': row['id'],
                'name': row['name'],
                'type': row['type'],
                'description': row['description'],
                'created_at': row['created_at']
            })
        
        conn.close()
        return agents
    except Exception as e:
        print(f"❌ Error fetching deleted agents: {e}")
        return []

def restore_agent(agent_id):
    """Restore a soft-deleted agent"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE agents
            SET is_deleted = 0
            WHERE id = ?
        ''', (agent_id,))
        
        conn.commit()
        conn.close()
        
        print(f"✅ Agent {agent_id} restored successfully")
        return True
    except Exception as e:
        print(f"❌ Error restoring agent: {e}")
        return False

if __name__ == '__main__':
    # Test the database functions
    print("Testing database functions...")
    init_db()
    
    # Create test agents
    create_agent("Test Summarizer", "Text Summarizer", "A test summarizer agent")
    create_agent("Test Sentiment", "Sentiment Analyzer", "A test sentiment analyzer")
    
    # Get all agents
    agents = get_all_agents()
    print(f"\nFound {len(agents)} agents:")
    for agent in agents:
        print(f"  - {agent['name']} ({agent['type']})")
