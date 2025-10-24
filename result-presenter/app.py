from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/result', methods=['POST'])
def display_result():
    """
    Accepts final analysis data and formats it for presentation (Fulfills NFR 2).
    """
    data = request.json
    big_o = data.get('big_o', 'N/A')
    explanation = data.get('explanation', 'No detailed analysis provided.')
    raw_input_summary = data.get('raw_input_summary', 'No input summary.')

    # Simple formatting to highlight the Big-O notation
    presentation = f"""
*** Algorithm Complexity Analysis ***
-----------------------------------
FINAL TIME COMPLEXITY:
{big_o} 
-----------------------------------
Detailed Analysis Breakdown:
{explanation}
-----------------------------------
Input Summary: {raw_input_summary}
"""
    
    # Return the structured data
    return jsonify({
        "big_o": big_o,
        "formatted_output": presentation
    }), 200

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "service": "result-presenter"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)