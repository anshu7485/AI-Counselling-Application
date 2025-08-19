
from flask import Flask, render_template, request, jsonify
from transformers import pipeline, set_seed

app = Flask(__name__)

# Load GPT-2 model once at startup
generator = pipeline('text-generation', model='gpt2')
set_seed(42)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

@app.route('/get_response', methods=['POST'])
def get_response():
    user_message = request.json.get('message', '')
    prompt = f"You are a helpful assistant. Answer the following question in a clear, point-wise manner:\nQuestion: {user_message}\nAnswer:"
    try:
        result = generator(prompt, max_length=100, num_return_sequences=1)
        ai_response = result[0]['generated_text'].split('Answer:')[-1].strip()
    except Exception as e:
        ai_response = f"Error: {str(e)}"
    return jsonify({"response": ai_response})

if __name__ == "__main__":
    app.run(debug=True)
