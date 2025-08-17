from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

@app.route('/get_response', methods=['POST'])
def get_response():
    user_message = request.json.get('message', '')

    # Gemini API details (directly using your key)
    GEMINI_API_KEY = "AIzaSyAHQ34zR3EYurqz7J2sySK2qDqTD-UQUoo"
    GEMINI_API_URL = f"https://generativelanguage.googleapis.com/v1/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"

    headers = {
        "Content-Type": "application/json"
    }

    # Prompt with instruction for point-wise output
    data = {
        "contents": [
            {
                "parts": [
                    {
                        "text": f"Answer the following question in clear, concise, numbered list format:\n\n{user_message}"
                    }
                ]
            }
        ]
    }

    try:
        response = requests.post(GEMINI_API_URL, headers=headers, data=json.dumps(data))
        if response.status_code == 200:
            gemini_data = response.json()
            ai_response = gemini_data["candidates"][0]["content"]["parts"][0]["text"]
        else:
            print("Gemini API error:", response.status_code, response.text)
            ai_response = f"Gemini API error {response.status_code}: {response.text}"
    except Exception as e:
        ai_response = f"Error: {str(e)}"

    return jsonify({"response": ai_response})

if __name__ == "__main__":
    app.run(debug=True)
