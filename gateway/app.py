import os
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
# Get the engine URL from environment variables set in docker-compose
ENGINE_URL = os.environ.get("ENGINE_URL") 
# Default timeout for external requests (NFR 4 input constraint time)
TIMEOUT = 5

@app.route('/analyze_algorithm', methods=['POST'])
def analyze():
    """Accepts code and forwards it to the complexity engine (FR 3)."""
    
    # 1. Input Validation
    try:
        data = request.get_json()
        code_snippet = data.get('code', '').strip()
    except:
        return jsonify({"error": "Invalid JSON input."}), 400

    if not code_snippet:
        return jsonify({"error": "No code provided for analysis."}), 400

    # Basic check for line count constraint (50-500 lines)
    line_count = len(code_snippet.split('\n'))
    if not (50 <= line_count <= 500):
         return jsonify({"error": f"Input code must be between 50 and 500 lines. Found {line_count} lines."}), 400

    print(f"Received code snippet ({line_count} lines). Forwarding to engine...")

    # 2. Forward to Complexity Engine (FR 1, FR 2)
    try:
        engine_response = requests.post(
            ENGINE_URL, 
            json={'code': code_snippet},
            timeout=TIMEOUT
        )
        engine_response.raise_for_status() # Raise exception for bad status codes (4xx or 5xx)
        
        # 3. Return the formatted result (which the Engine received from Presentation)
        return jsonify(engine_response.json()), 200

    except requests.exceptions.Timeout:
        # Handles NFR 4 time constraint failure
        return jsonify({
            "error": "Analysis timed out (exceeded 5 seconds).",
            "details": "The input code may be too complex or the engine is overloaded."
        }), 504
    except requests.exceptions.ConnectionError:
        # NFR 3 clear error message
        return jsonify({
            "error": "Service Unavailable.",
            "details": f"Could not connect to the Complexity Engine at {ENGINE_URL}. Check Docker network."
        }), 503
    except requests.exceptions.HTTPError as e:
        # Handle errors reported by the Engine (e.g., malformed request)
        return jsonify(e.response.json()), e.response.status_code
    except Exception as e:
        # Generic error fallback
        return jsonify({"error": f"An unexpected error occurred: {str(e)}", "details": "See logs."}), 500


if __name__ == '__main__':
    # Run Flask on all interfaces
    app.run(host='0.0.0.0', port=5000)