import os
import math
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
# Get the presentation URL from environment variables set in docker-compose
PRESENTATION_URL = os.environ.get("PRESENTATION_URL")

# --- CORE COMPLEXITY LOGIC (FR 4, FR 5) ---

def master_theorem_solver(a, b, f_n_power):
    """
    Applies the Master Theorem to solve recurrence relations of the form 
    T(n) = aT(n/b) + Theta(n^k). (FR 5)

    Args:
        a (int): Number of subproblems (a >= 1).
        b (int): Factor by which the subproblem size is reduced (b > 1).
        f_n_power (float): Exponent 'k' of the non-recursive work f(n) = n^k.
    
    Returns:
        tuple: (Big-O notation string, explanation list)
    """
    if a < 1 or b <= 1:
        return ("O(1)", ["Invalid Master Theorem parameters (a < 1 or b <= 1)."])

    # 1. Calculate the critical exponent: log_b(a)
    try:
        critical_exp = math.log(a, b)
    except ValueError:
        return ("Error", ["Cannot compute log_b(a). Check parameters."])

    # 2. Compare log_b(a) with k (f_n_power)
    
    if critical_exp > f_n_power:
        # Case 1: T(n) = Theta(n^(log_b(a)))
        big_o = f"O(n^{critical_exp:.2f})"
        steps = [
            f"Critical exponent (log_b(a)): log_{b}({a}) = {critical_exp:.2f}",
            f"Non-recursive exponent (k): {f_n_power}",
            f"Case 1 applies: log_b(a) > k ({critical_exp:.2f} > {f_n_power})",
            f"Result is determined by the recursive cost: T(n) = \u0398(n^{critical_exp:.2f})"
        ]
    elif critical_exp == f_n_power:
        # Case 2: T(n) = Theta(n^k * log n)
        big_o = f"O(n^{f_n_power} log n)"
        steps = [
            f"Critical exponent (log_b(a)): {critical_exp:.2f}",
            f"Non-recursive exponent (k): {f_n_power}",
            f"Case 2 applies: log_b(a) = k ({critical_exp:.2f} = {f_n_power})",
            f"Result includes a logarithmic factor: T(n) = \u0398(n^{f_n_power} log n)"
        ]
    else: # critical_exp < f_n_power
        # Case 3: T(n) = Theta(f(n)) = Theta(n^k)
        # Regularity condition check (simplified): a*f(n/b) <= c*f(n) for c<1. 
        # Assuming regularity for this simplified model.
        big_o = f"O(n^{f_n_power})"
        steps = [
            f"Critical exponent (log_b(a)): {critical_exp:.2f}",
            f"Non-recursive exponent (k): {f_n_power}",
            f"Case 3 applies: log_b(a) < k ({critical_exp:.2f} < {f_n_power})",
            f"Result is determined by the non-recursive cost: T(n) = \u0398(n^{f_n_power})"
        ]
        
    return big_o, steps

def analyze_code_snippet(code):
    """
    Mocks the complexity analysis by checking for keywords and applying Master Theorem.
    In a real system, this would involve AST parsing and static analysis.
    """
    
    # Simple heuristic to identify a divide-and-conquer pattern (e.g., Merge Sort or Binary Search)
    if "merge" in code.lower() and "sort" in code.lower() and "recursive" in code.lower():
        a, b, k = 2, 2, 1.0 # T(n) = 2T(n/2) + n (Merge Sort)
        recurrence = f"T(n) = {a}T(n/{b}) + n^{k:.1f}"
    elif "binary" in code.lower() and "search" in code.lower() and "recursive" in code.lower():
        a, b, k = 1, 2, 0.0 # T(n) = T(n/2) + 1 (Binary Search)
        recurrence = f"T(n) = {a}T(n/{b}) + 1"
    elif "loop" in code.lower() and "i * i" in code.lower():
        # Heuristic for an O(sqrt(n)) or O(log n) loop, simplifying to O(n) for stability
        a, b, k = 0, 0, 1.0 
        return {
            "big_o": "O(n)",
            "recurrence": "T(n) = T(n-1) + 1 (Approximate loop model)",
            "steps": ["Identified simple iteration (looping structure).", "Complexity estimated as linear O(n)."]
        }
    else:
        # Default/Fallback to a simple linear analysis for unknown code (e.g., a basic for loop)
        a, b, k = 0, 0, 1.0 
        return {
            "big_o": "O(n)",
            "recurrence": "N/A (Non-recursive structure assumed)",
            "steps": ["Code structure not recognized as standard recurrence.", "Defaulting to linear time complexity O(n)."]
        }

    # If a recurrence was identified, solve it using the Master Theorem solver
    big_o, steps = master_theorem_solver(a, b, k)
    
    return {
        "big_o": big_o,
        "recurrence": recurrence,
        "steps": steps
    }


# --- API ENDPOINT ---

@app.route('/analyze', methods=['POST'])
def analyze():
    """Receives code, runs analysis, and forwards results to Presentation (FR 4)."""
    
    try:
        code = request.json.get('code', '')
    except:
        return jsonify({"error": "Invalid JSON input."}), 400

    if not code:
        return jsonify({"error": "No code provided"}), 400

    print("Running complexity analysis...")
    # 1. Analyze the code snippet
    analysis_result = analyze_code_snippet(code) 
    
    print("Analysis complete. Forwarding to presentation service...")

    # 2. Forward results to Presentation Service (FR 6)
    try:
        response = requests.post(PRESENTATION_URL, json=analysis_result)
        response.raise_for_status()
        
        # 3. Return the formatted result back to the Gateway
        return jsonify(response.json()), 200 
    
    except requests.exceptions.ConnectionError:
        return jsonify({
            "error": "Presentation Service Unavailable.",
            "details": f"Could not connect to the Presentation Service at {PRESENTATION_URL}. Check Docker network."
        }), 503
    except requests.exceptions.HTTPError as e:
        return jsonify({"error": "Presentation service failed to format result."}), e.response.status_code
    except Exception as e:
        return jsonify({"error": f"An unexpected error occurred in the engine: {str(e)}"}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)