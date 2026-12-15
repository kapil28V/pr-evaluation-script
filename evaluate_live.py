import urllib.request
import json
import sys

BASE_URL = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "http://127.0.0.1:5000"

score = 0


def fetch(path):
    try:
        with urllib.request.urlopen(
            BASE_URL + path, timeout=5
        ) as response:
            return response.status, response.read().decode()
    except Exception as error:
        print(f"Request failed: {path} - {error}")
        return 0, ""


def check(condition, description):
    global score

    if condition:
        score += 20
        print(f"PASS: {description}")
    else:
        print(f"FAIL: {description}")


print("===== LIVE APPLICATION EVALUATION =====")

home_status, home_body = fetch("/")
health_status, health_body = fetch("/health")
about_status, about_body = fetch("/about")

# Test 1
check(home_status == 200, "Homepage is accessible")

# Test 2
check(
    "Welcome to Jenkins" in home_body,
    "Homepage returns correct content"
)

# Test 3
check(health_status == 200, "Health endpoint is accessible")

# Test 4
try:
    health_data = json.loads(health_body)
    healthy = (
        isinstance(health_data, dict)
        and health_data.get("status") == "healthy"
    )
except (ValueError, TypeError):
    healthy = False

check(healthy, "Application health status is healthy")

# Test 5
check(
    about_status == 200 and "About page" in about_body,
    "About page is working correctly"
)

print("--------------------------------")
print(f"FINAL SCORE: {score}/100")

if score > 75:
    print("RESULT: APPROVED")
else:
    print("RESULT: REJECTED")

print("================================")
