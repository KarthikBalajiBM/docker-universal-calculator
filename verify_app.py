import requests
import threading
import time
import sys
from app import app

def run_server():
    app.run(port=5001)

def test_endpoints():
    base_url = "http://localhost:5001"
    
    # Give server time to start
    time.sleep(2)
    
    tests = [
        ("Home", "/"),
        ("Temperature", "/temperature?value=100&from=C&to=F"),
        ("Temperature Invalid", "/temperature?value=100&from=X&to=Y", 400),
        ("Scientific", "/scientific?op=sin&value=0"),
        ("Scientific Invalid", "/scientific?op=bad&value=0", 400),
        ("Length", "/length?value=1&from=km&to=m"),
        ("Currency", "/currency?amount=10&from=USD&to=EUR") # Might fail if API key/network issues, but checks code path
    ]
    
    success = True
    for name, path, *status in tests:
        expected = status[0] if status else 200
        try:
            r = requests.get(f"{base_url}{path}")
            if r.status_code != expected:
                print(f"[FAIL] {name}: Got {r.status_code}, expected {expected}")
                success = False
            else:
                print(f"[PASS] {name}")
        except Exception as e:
            print(f"[ERROR] {name}: {e}")
            success = False
            
    return success

if __name__ == "__main__":
    # Start server in thread
    t = threading.Thread(target=run_server, daemon=True)
    t.start()
    
    try:
        if test_endpoints():
            print("\nAll tests passed!")
            sys.exit(0)
        else:
            print("\nSome tests failed.")
            sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(0)
