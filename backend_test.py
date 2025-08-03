import requests
import sys
import json
from datetime import datetime

class PetCareHubAPITester:
    def __init__(self, base_url="http://localhost:8001"):
        self.base_url = base_url
        self.token = "demo-token"
        self.headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        self.tests_run = 0
        self.tests_passed = 0

    def run_test(self, name, method, endpoint, expected_status, data=None):
        """Run a single API test"""
        url = f"{self.base_url}/{endpoint}"
        
        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        print(f"   URL: {url}")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=self.headers, timeout=10)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=self.headers, timeout=10)
            elif method == 'PUT':
                response = requests.put(url, json=data, headers=self.headers, timeout=10)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json()
                    if isinstance(response_data, list):
                        print(f"   Response: List with {len(response_data)} items")
                    elif isinstance(response_data, dict):
                        print(f"   Response keys: {list(response_data.keys())}")
                    return True, response_data
                except:
                    print(f"   Response: {response.text[:100]}...")
                    return True, {}
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                print(f"   Error: {response.text}")
                return False, {}

        except requests.exceptions.ConnectionError:
            print(f"❌ Failed - Connection Error: Could not connect to {url}")
            return False, {}
        except requests.exceptions.Timeout:
            print(f"❌ Failed - Timeout: Request timed out")
            return False, {}
        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_root_endpoint(self):
        """Test root endpoint"""
        return self.run_test("Root Endpoint", "GET", "", 200)

    def test_dashboard_overview(self):
        """Test dashboard overview endpoint"""
        success, data = self.run_test("Dashboard Overview", "GET", "api/dashboard/overview", 200)
        if success and data:
            expected_keys = ['appointments_today', 'pending_tasks', 'unread_alerts', 'active_pets', 'clinic_id']
            missing_keys = [key for key in expected_keys if key not in data]
            if missing_keys:
                print(f"   ⚠️  Missing keys: {missing_keys}")
            else:
                print(f"   📊 Metrics: {data['appointments_today']} appointments, {data['pending_tasks']} tasks, {data['unread_alerts']} alerts, {data['active_pets']} pets")
        return success

    def test_todays_appointments(self):
        """Test today's appointments endpoint"""
        success, data = self.run_test("Today's Appointments", "GET", "api/appointments/today", 200)
        if success and data:
            print(f"   📅 Found {len(data)} appointments today")
            if len(data) > 0:
                apt = data[0]
                required_fields = ['id', 'pet_id', 'veterinarian_id', 'appointment_date', 'reason', 'status']
                missing_fields = [field for field in required_fields if field not in apt]
                if missing_fields:
                    print(f"   ⚠️  Missing appointment fields: {missing_fields}")
                else:
                    print(f"   🐾 First appointment: {apt.get('reason', 'N/A')} - Status: {apt.get('status', 'N/A')}")
        return success

    def test_pets_endpoint(self):
        """Test pets endpoint"""
        success, data = self.run_test("Pets Registry", "GET", "api/pets", 200)
        if success and data:
            print(f"   🐕 Found {len(data)} pets")
            if len(data) > 0:
                pet = data[0]
                required_fields = ['id', 'name', 'species', 'breed', 'owner_id']
                missing_fields = [field for field in required_fields if field not in pet]
                if missing_fields:
                    print(f"   ⚠️  Missing pet fields: {missing_fields}")
                else:
                    print(f"   🐾 First pet: {pet.get('name', 'N/A')} ({pet.get('species', 'N/A')})")
        return success

    def test_tasks_endpoint(self):
        """Test tasks endpoint"""
        success, data = self.run_test("Tasks", "GET", "api/tasks", 200)
        if success and data:
            print(f"   📋 Found {len(data)} tasks")
            if len(data) > 0:
                task = data[0]
                required_fields = ['id', 'title', 'status', 'priority']
                missing_fields = [field for field in required_fields if field not in task]
                if missing_fields:
                    print(f"   ⚠️  Missing task fields: {missing_fields}")
                else:
                    print(f"   ✅ First task: {task.get('title', 'N/A')} - Status: {task.get('status', 'N/A')}")
        return success

    def test_alerts_endpoint(self):
        """Test alerts endpoint"""
        success, data = self.run_test("Alerts", "GET", "api/alerts", 200)
        if success and data:
            print(f"   🚨 Found {len(data)} alerts")
            if len(data) > 0:
                alert = data[0]
                required_fields = ['id', 'title', 'message', 'priority', 'is_read']
                missing_fields = [field for field in required_fields if field not in alert]
                if missing_fields:
                    print(f"   ⚠️  Missing alert fields: {missing_fields}")
                else:
                    print(f"   🔔 First alert: {alert.get('title', 'N/A')} - Read: {alert.get('is_read', 'N/A')}")
        return success

    def test_ai_insights(self):
        """Test AI insights endpoint"""
        success, data = self.run_test("AI Insights", "GET", "api/ai/insights", 200)
        if success and data:
            print(f"   🤖 Found {len(data)} AI insights")
            if len(data) > 0:
                insight = data[0]
                required_fields = ['type', 'title', 'message', 'confidence']
                missing_fields = [field for field in required_fields if field not in insight]
                if missing_fields:
                    print(f"   ⚠️  Missing insight fields: {missing_fields}")
                else:
                    print(f"   💡 First insight: {insight.get('title', 'N/A')} (confidence: {insight.get('confidence', 'N/A')})")
        return success

    def test_task_status_update(self):
        """Test task status update endpoint"""
        # First get tasks to find a task ID
        success, tasks = self.run_test("Get Tasks for Update", "GET", "api/tasks", 200)
        if not success or not tasks:
            print("   ❌ Cannot test task update - no tasks found")
            return False
        
        task_id = tasks[0]['id']
        success = self.run_test("Update Task Status", "PUT", f"api/tasks/{task_id}/status?status=in_progress", 200)
        return success

    def test_alert_mark_read(self):
        """Test mark alert as read endpoint"""
        # First get alerts to find an alert ID
        success, alerts = self.run_test("Get Alerts for Update", "GET", "api/alerts", 200)
        if not success or not alerts:
            print("   ❌ Cannot test alert update - no alerts found")
            return False
        
        alert_id = alerts[0]['id']
        success = self.run_test("Mark Alert Read", "PUT", f"api/alerts/{alert_id}/read", 200)
        return success

def main():
    print("🐾 PetCare Hub API Testing Suite")
    print("=" * 50)
    
    # Test with localhost first
    tester = PetCareHubAPITester("http://localhost:8001")
    
    # Run all tests
    test_methods = [
        tester.test_root_endpoint,
        tester.test_dashboard_overview,
        tester.test_todays_appointments,
        tester.test_pets_endpoint,
        tester.test_tasks_endpoint,
        tester.test_alerts_endpoint,
        tester.test_ai_insights,
        tester.test_task_status_update,
        tester.test_alert_mark_read
    ]
    
    for test_method in test_methods:
        try:
            test_method()
        except Exception as e:
            print(f"❌ Test failed with exception: {str(e)}")
    
    # Print final results
    print("\n" + "=" * 50)
    print(f"📊 Final Results: {tester.tests_passed}/{tester.tests_run} tests passed")
    
    if tester.tests_passed == tester.tests_run:
        print("🎉 All tests passed! Backend API is working correctly.")
        return 0
    else:
        print(f"⚠️  {tester.tests_run - tester.tests_passed} tests failed. Check the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())