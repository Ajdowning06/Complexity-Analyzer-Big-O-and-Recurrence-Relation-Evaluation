from flask import Flask, request, jsonify

app = Flask(__name__)

# ANSI escape codes for basic terminal colors (optional, for fun)
RED = "\033[91m"
GREEN = "\033[92m"
ENDC = "\033[0m"

@app.route('/format', methods=['POST'])
def format_result():
    """Receives analysis data and formats the final output (NFR 2, FR 6)."""
    
    try:
        data = request.get_json()
    except:
        # NFR 3 clear error message
        return jsonify({"error": "Invalid JSON data received from Engine."}), 400

    big_o = data.get('big_o', 'N/A')
    recurrence = data.get('recurrence', 'N/A')
    steps = data.get('steps', [])

    # Ensure required data is present
    if big_o == 'N/A' or not steps:
        # NFR 3 clear error message
        return jsonify({
            "error": "Incomplete analysis data received.",
            "details": "Missing 'big_o' or 'steps' from the complexity engine."
        }), 400

    print(f"{GREEN}--- Formatting Complete: {big_o} ---{ENDC}")

    # Build the structured output (NFR 2)
    formatted_output = {
        "title": "Algorithm Complexity Analyzer Results",
        "result_status": "Success",
        
        # Big-O notation displayed prominently (NFR 2)
        "time_complexity": big_o, 
        
        "details": {
            "Recurrence_Relation": recurrence,
            "Analysis_Breakdown": steps,
            "Explanation_Summary": "The complexity was determined by solving the recurrence relation or modeling the iterative structure.",
            "Source_Engine": "Master Theorem Solver (Simplified Model)"
        },
        "help_note": "For recursive functions, complexity often depends on the base case and the cost of combining subproblems."
    }

    return jsonify(formatted_output), 200

if __name__ == '__main__':
    # Running on internal port 8080
    app.run(host='0.0.0.0', port=8080)
    