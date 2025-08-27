#!/usr/bin/env python3
"""
Healthcare Chatbot Application Test Script
Tests the complete workflow of the application
"""

import requests
import json
import os
import time

# Configuration
BACKEND_URL = "http://localhost:12000"
FRONTEND_URL = "http://localhost:3002"
TEST_PDF = "test_document.pdf"

def test_backend_direct():
    """Test backend API directly"""
    print("🔍 Testing Backend API directly...")
    
    # Test health endpoint
    try:
        response = requests.get(f"{BACKEND_URL}/health")
        print(f"✅ Health check: {response.json()}")
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return False
    
    # Create session
    try:
        response = requests.post(f"{BACKEND_URL}/session")
        session_data = response.json()
        session_id = session_data["session_id"]
        print(f"✅ Session created: {session_id[:8]}...")
    except Exception as e:
        print(f"❌ Session creation failed: {e}")
        return False
    
    # Upload document
    if os.path.exists(TEST_PDF):
        try:
            with open(TEST_PDF, 'rb') as f:
                files = {'file': f}
                data = {'session_id': session_id}
                response = requests.post(f"{BACKEND_URL}/upload", files=files, data=data)
                upload_result = response.json()
                print(f"✅ Document uploaded: {upload_result['pages']} pages processed")
        except Exception as e:
            print(f"❌ Document upload failed: {e}")
            return False
    else:
        print(f"⚠️  Test PDF not found: {TEST_PDF}")
        return False
    
    # Query document
    try:
        query_data = {
            "question": "What is this document about?",
            "session_id": session_id
        }
        response = requests.post(f"{BACKEND_URL}/query", json=query_data)
        query_result = response.json()
        print(f"✅ Query successful: {len(query_result['answer'])} characters in response")
        print(f"   Sources found: {len(query_result.get('sources', []))}")
    except Exception as e:
        print(f"❌ Query failed: {e}")
        return False
    
    return True

def test_frontend_proxy():
    """Test frontend proxy functionality"""
    print("\n🌐 Testing Frontend Proxy...")
    
    # Test health through proxy
    try:
        response = requests.get(f"{FRONTEND_URL}/health")
        print(f"✅ Proxy health check: {response.json()}")
    except Exception as e:
        print(f"❌ Proxy health check failed: {e}")
        return False
    
    # Create session through proxy
    try:
        response = requests.post(f"{FRONTEND_URL}/session")
        session_data = response.json()
        session_id = session_data["session_id"]
        print(f"✅ Proxy session created: {session_id[:8]}...")
    except Exception as e:
        print(f"❌ Proxy session creation failed: {e}")
        return False
    
    # Upload through proxy
    if os.path.exists(TEST_PDF):
        try:
            with open(TEST_PDF, 'rb') as f:
                files = {'file': f}
                data = {'session_id': session_id}
                response = requests.post(f"{FRONTEND_URL}/upload", files=files, data=data)
                upload_result = response.json()
                print(f"✅ Proxy upload: {upload_result['pages']} pages processed")
        except Exception as e:
            print(f"❌ Proxy upload failed: {e}")
            return False
    
    # Query through proxy
    try:
        query_data = {
            "question": "What health topics are covered?",
            "session_id": session_id
        }
        response = requests.post(f"{FRONTEND_URL}/query", json=query_data)
        query_result = response.json()
        print(f"✅ Proxy query successful: {len(query_result['answer'])} characters in response")
    except Exception as e:
        print(f"❌ Proxy query failed: {e}")
        return False
    
    return True

def test_frontend_ui():
    """Test frontend UI accessibility"""
    print("\n🎨 Testing Frontend UI...")
    
    try:
        response = requests.get(FRONTEND_URL, timeout=5)
        if response.status_code == 200 and "Healthcare" in response.text:
            print("✅ Frontend UI is accessible and contains expected content")
            return True
        else:
            print(f"❌ Frontend UI test failed: Status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Frontend UI test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Healthcare Chatbot Application Test Suite")
    print("=" * 50)
    
    # Check if servers are running
    print("📋 Pre-flight checks...")
    
    backend_running = False
    frontend_running = False
    
    try:
        requests.get(BACKEND_URL, timeout=2)
        backend_running = True
        print("✅ Backend server is running")
    except:
        print("❌ Backend server is not accessible")
    
    try:
        requests.get(FRONTEND_URL, timeout=2)
        frontend_running = True
        print("✅ Frontend server is running")
    except:
        print("❌ Frontend server is not accessible")
    
    if not backend_running or not frontend_running:
        print("\n⚠️  Please ensure both servers are running:")
        print("   Backend:  uvicorn main:app --host 0.0.0.0 --port 12000")
        print("   Frontend: npm run dev (in frontend directory)")
        return
    
    # Run tests
    tests_passed = 0
    total_tests = 3
    
    if test_backend_direct():
        tests_passed += 1
    
    if test_frontend_proxy():
        tests_passed += 1
    
    if test_frontend_ui():
        tests_passed += 1
    
    # Results
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! The application is working correctly.")
        print("\n📝 Next steps:")
        print("   1. Open your browser to the frontend URL")
        print("   2. Upload a PDF document")
        print("   3. Ask questions about the document")
        print("   4. Enjoy the AI-powered healthcare insights!")
    else:
        print("⚠️  Some tests failed. Please check the error messages above.")
    
    print(f"\n🔗 Application URLs:")
    print(f"   Backend API: {BACKEND_URL}")
    print(f"   Frontend UI: {FRONTEND_URL}")

if __name__ == "__main__":
    main()