
import os
import sys

def evaluate_application(source_dir):

    score = 0
    report = []

    app_file = os.path.join(source_dir, "app.py")

    # Check 1: app.py file exists
    if os.path.isfile(app_file):
        score += 20
        report.append("PASS: app.py file exists")
        
        with open(app_file, "r") as file:
            code = file.read()

        # Check 2: Flask is imported
        if "from flask import Flask" in code:
            score += 20
            report.append("PASS: Flask is imported")
        else:
            report.append("FAIL: Flask import is missing")

        # Check 3: Flask application is initialized
        if "app = Flask(__name__)" in code:
            score += 20
            report.append("PASS: Flask application is initialized")
        else:
            report.append("FAIL: Flask application initialization is missing")

        # Check 4: Homepage route exists
        if '@app.route("/")' in code:
            score += 20
            report.append("PASS: Homepage route exists")
        else:
            report.append("FAIL: Homepage route is missing")

        # Check 5: Health route exists
        if '@app.route("/health")' in code:
            score += 20
            report.append("PASS: Health route exists")
        else:
            report.append("FAIL: Health route is missing")

    else:
        report.append("FAIL: app.py file does not exist")

    print("\n===== APPLICATION EVALUATION REPORT =====")

    for item in report:
        print(item)

    print("-----------------------------------------")
    print(f"FINAL SCORE: {score}/100")

    if score > 75:
        print("RESULT: APPROVED")
    else:
        print("RESULT: REJECTED")

    print("=========================================")

    return score


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python evaluate.py <source_directory>")
        sys.exit(1)

    source_directory = sys.argv[1]

    evaluate_application(source_directory)
