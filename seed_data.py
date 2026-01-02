#!/usr/bin/env python3
"""
Seed script to populate the database with sample agents
Run this after initializing the database to add example data
"""

import sqlite3
from datetime import datetime

DATABASE_NAME = 'agents.db'

def seed_database():
    """Populate database with sample agents"""
    print("🌱 Starting database seeding...")
    
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    # Check if agents already exist
    cursor.execute('SELECT COUNT(*) FROM agents WHERE is_deleted = 0')
    count = cursor.fetchone()[0]
    
    if count > 0:
        print(f"⚠️  Database already has {count} agents. Do you want to add more? (y/n)")
        response = input().lower()
        if response != 'y':
            print("❌ Seeding cancelled.")
            conn.close()
            return
    
    sample_agents = [
        (
            'Quick Summarizer',
            'Text Summarizer',
            'Condenses long text into key points by extracting the first 3 sentences'
        ),
        (
            'Sentiment Pro',
            'Sentiment Analyzer',
            'Analyzes emotional tone of text and provides confidence scores'
        ),
        (
            'Keyword Master',
            'Keyword Extractor',
            'Extracts important keywords from text based on frequency analysis'
        ),
        (
            'LangDetect AI',
            'Language Detector',
            'Identifies the language of input text with high accuracy'
        ),
        (
            'TextClean Pro',
            'Text Cleaner',
            'Removes special characters, extra whitespace, and normalizes text'
        ),
        (
            'FAQ Assistant',
            'FAQ/QA Bot',
            'Answers common questions about AI, Machine Learning, Python, and Flask'
        ),
        (
            'Content Analyzer',
            'Text Summarizer',
            'Advanced summarization tool for articles and documents'
        ),
        (
            'Mood Detector',
            'Sentiment Analyzer',
            'Detects mood and emotional patterns in user feedback and reviews'
        ),
        (
            'SEO Keyword Tool',
            'Keyword Extractor',
            'Optimized for extracting SEO-relevant keywords from web content'
        ),
        (
            'Multilang Detect',
            'Language Detector',
            'Supports detection of 20+ languages including Asian and European languages'
        ),
    ]
    
    try:
        cursor.executemany('''
            INSERT INTO agents (name, type, description)
            VALUES (?, ?, ?)
        ''', sample_agents)
        
        conn.commit()
        
        # Get count of inserted records
        cursor.execute('SELECT COUNT(*) FROM agents WHERE is_deleted = 0')
        total_count = cursor.fetchone()[0]
        
        print(f"✅ Successfully seeded {len(sample_agents)} agents!")
        print(f"📊 Total active agents in database: {total_count}")
        
        # Display the seeded agents
        cursor.execute('''
            SELECT id, name, type
            FROM agents
            WHERE is_deleted = 0
            ORDER BY id DESC
            LIMIT ?
        ''', (len(sample_agents),))
        
        print("\n📋 Newly added agents:")
        for row in cursor.fetchall():
            print(f"   #{row[0]}: {row[1]} ({row[2]})")
        
    except sqlite3.Error as e:
        print(f"❌ Error seeding database: {e}")
        conn.rollback()
    finally:
        conn.close()
    
    print("\n✨ Seeding complete! You can now run the application.")
    print("   Run: python app.py")

def clear_database():
    """Clear all agents from database (for testing)"""
    print("⚠️  WARNING: This will delete ALL agents from the database!")
    print("Are you sure? Type 'yes' to confirm: ")
    response = input().lower()
    
    if response != 'yes':
        print("❌ Clear operation cancelled.")
        return
    
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    try:
        cursor.execute('DELETE FROM agents')
        conn.commit()
        print("✅ All agents cleared from database!")
    except sqlite3.Error as e:
        print(f"❌ Error clearing database: {e}")
    finally:
        conn.close()

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == '--clear':
        clear_database()
    else:
        seed_database()
