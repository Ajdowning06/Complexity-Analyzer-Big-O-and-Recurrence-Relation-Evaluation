from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
# The hostname 'recurrence-solver' is recognized by the Docker network
SOLVER_URL = 'http://recurrence-solver:5001/solve'
PRESENTER_URL = 'http://result-presenter:5002/result'

@app.route('/analyze', methods=['POST'])
def analyze_code():
    """
    Accepts code, sends mock recurrence to solver, and sends final data to presenter.
    """
    code_snippet = request.json.get('code', 'No code provided.')
    
    # MOCK ANALYSIS: Assuming a Divide-and-Conquer algorithm like Merge Sort
    mock_recurrence_data = {
        "recurrence": "T(n) = 2T(n/2) + n",
        "a": 2, 
        "b": 2, 
        "f_n": "n",
        "input_code_summary": f"Analyzed code of length {len(code_snippet)}."
    }

    try:
        # 1. Send model to Recurrence Solver
        solver_response = requests.post(SOLVER_URL, json=mock_recurrence_data)
        solver_response.raise_for_status() 
        solver_data = solver_response.json()
        
        # 2. Send final result to Result Presenter
        presenter_response = requests.post(PRESENTER_URL, json=solver_data)
        presenter_response.raise_for_status() 

        # 3. Return the Presenter's formatted output to the user
        return jsonify(presenter_response.json()), 200

    except requests.exceptions.RequestException as e:
        error_msg = f"Error in pipeline communication: {e}"
        return jsonify({"error": error_msg, "step": "communication"}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "service": "code-analyzer"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)