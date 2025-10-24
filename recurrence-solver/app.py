from flask import Flask, request, jsonify
import math

app = Flask(__name__)

def solve_master_theorem(a, b, f_n_power):
    """
    Simulates solving T(n) = aT(n/b) + n^k using the Master Theorem logic.
    """
    try:
        log_b_a = math.log(a, b)
    except (ValueError, ZeroDivisionError):
        return "N/A", "Error: Invalid recurrence parameters."

    k = f_n_power 

    if k < log_b_a:
        big_o = f"O(n^{round(log_b_a, 2)})"
        reasoning = f"Case 1: $k = {k}$ < $\log_b a = {round(log_b_a, 2)}$. Recursive calls dominate."
    elif abs(k - log_b_a) < 0.001: # Use small epsilon for float comparison
        big_o = f"O(n^{round(log_b_a, 2)} \log n)"
        reasoning = f"Case 2: $k \approx \log_b a$. Costs are balanced."
    else: # k > log_b_a (Case 3)
        big_o = f"O(n^{k})"
        reasoning = f"Case 3: $k = {k}$ > $\log_b a = {round(log_b_a, 2)}$. Root work dominates."
        
    return big_o, reasoning

@app.route('/solve', methods=['POST'])
def solve_recurrence():
    """
    Accepts recurrence parameters and solves for Big-O.
    """
    data = request.json
    a = data.get('a', 1)
    b = data.get('b', 1)
    f_n = data.get('f_n', '1')
    recurrence_str = data.get('recurrence', 'Unknown')
    input_code_summary = data.get('input_code_summary', '')
    
    # Basic parsing for f_n = n^k
    f_n_power = 0
    if f_n == 'n': f_n_power = 1.0
    
    big_o, explanation = solve_master_theorem(a, b, f_n_power)

    result = {
        "big_o": big_o,
        "explanation": f"Recurrence Relation: ${recurrence_str}$.\n\nAnalysis:\n{explanation}",
        "raw_input_summary": input_code_summary
    }
    
    return jsonify(result), 200

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "service": "recurrence-solver"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)