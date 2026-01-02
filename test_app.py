#!/usr/bin/env python3
"""
Basic tests for Agent Marketplace
Run with: python test_app.py
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    try:
        import flask
        print("  ✅ Flask imported successfully")
        
        from database import init_db, create_agent, get_all_agents
        print("  ✅ Database module imported successfully")
        
        from app import app, process_agent
        print("  ✅ App module imported successfully")
        
        return True
    except ImportError as e:
        print(f"  ❌ Import error: {e}")
        return False

def test_database():
    """Test database operations"""
    print("\n🧪 Testing database...")
    try:
        from database import init_db, create_agent, get_all_agents, get_agent_by_id
        
        # Initialize database
        init_db()
        print("  ✅ Database initialized")
        
        # Create test agent
        success = create_agent("Test Agent", "Text Summarizer", "Test description")
        if success:
            print("  ✅ Agent created successfully")
        else:
            print("  ❌ Failed to create agent")
            return False
        
        # Get all agents
        agents = get_all_agents()
        if len(agents) > 0:
            print(f"  ✅ Retrieved {len(agents)} agents")
        else:
            print("  ⚠️  No agents found")
        
        return True
    except Exception as e:
        print(f"  ❌ Database error: {e}")
        return False

def test_agent_processing():
    """Test agent processing functions"""
    print("\n🧪 Testing agent processing...")
    try:
        from app import process_agent
        
        # Test Text Summarizer
        result = process_agent("Text Summarizer", "This is a test. This is another sentence. And a third one.")
        if result and "Summary:" in result:
            print("  ✅ Text Summarizer works")
        else:
            print("  ❌ Text Summarizer failed")
            return False
        
        # Test Sentiment Analyzer
        result = process_agent("Sentiment Analyzer", "This is amazing and wonderful!")
        if result and "Sentiment:" in result:
            print("  ✅ Sentiment Analyzer works")
        else:
            print("  ❌ Sentiment Analyzer failed")
            return False
        
        # Test Keyword Extractor
        result = process_agent("Keyword Extractor", "Python python programming code python")
        if result and "Keywords:" in result:
            print("  ✅ Keyword Extractor works")
        else:
            print("  ❌ Keyword Extractor failed")
            return False
        
        print("  ✅ All agent types working")
        return True
    except Exception as e:
        print(f"  ❌ Processing error: {e}")
        return False

def test_flask_app():
    """Test Flask app configuration"""
    print("\n🧪 Testing Flask app...")
    try:
        from app import app
        
        if app:
            print("  ✅ Flask app created")
        
        if app.secret_key:
            print("  ✅ Secret key configured")
        
        # Test that routes exist
        routes = [str(rule) for rule in app.url_map.iter_rules()]
        expected_routes = ['/', '/register', '/agents', '/run/<agent_id>', '/delete/<agent_id>']
        
        for route in expected_routes:
            if any(route in r for r in routes):
                print(f"  ✅ Route {route} exists")
            else:
                print(f"  ⚠️  Route {route} not found")
        
        return True
    except Exception as e:
        print(f"  ❌ Flask app error: {e}")
        return False

def test_templates():
    """Test if template files exist"""
    print("\n🧪 Testing templates...")
    templates = ['base.html', 'index.html', 'register.html', 'run_agent.html']
    
    all_exist = True
    for template in templates:
        path = os.path.join('templates', template)
        if os.path.exists(path):
            print(f"  ✅ {template} exists")
        else:
            print(f"  ❌ {template} not found")
            all_exist = False
    
    return all_exist

def test_static_files():
    """Test if static files exist"""
    print("\n🧪 Testing static files...")
    
    css_path = os.path.join('static', 'style.css')
    if os.path.exists(css_path):
        print("  ✅ style.css exists")
        return True
    else:
        print("  ❌ style.css not found")
        return False

def run_all_tests():
    """Run all tests"""
    print("=" * 50)
    print("🧪 Agent Marketplace Test Suite")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("Database", test_database),
        ("Agent Processing", test_agent_processing),
        ("Flask App", test_flask_app),
        ("Templates", test_templates),
        ("Static Files", test_static_files),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Summary")
    print("=" * 50)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status} - {test_name}")
    
    print("\n" + "=" * 50)
    print(f"Results: {passed}/{total} tests passed")
    print("=" * 50)
    
    if passed == total:
        print("\n🎉 All tests passed! You're ready to run the application.")
        print("   Run: python app.py")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please check the errors above.")
        return 1

if __name__ == '__main__':
    sys.exit(run_all_tests())
