from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat')
def chat():
    return render_template('chat.html')

@app.route('/get_response', methods=['POST'])
def get_response():
    user_message = request.json.get('message', '').lower()
    # FAQ answers for general questions
    faq = {
        'what is machine learning': [
            "1. Machine learning is a branch of artificial intelligence (AI).",
            "2. It enables computers to learn from data without explicit programming.",
            "3. Machine learning algorithms identify patterns and make predictions or decisions.",
            "4. Applications include image recognition, speech processing, and recommendation systems."
        ],
        'what is ai': [
            "1. AI stands for Artificial Intelligence.",
            "2. It refers to machines simulating human intelligence processes.",
            "3. AI includes learning, reasoning, problem-solving, and perception.",
            "4. Examples: virtual assistants, self-driving cars, and smart devices."
        ],
        'how to reduce stress': [
            "1. Practice deep breathing and meditation.",
            "2. Exercise regularly to release tension.",
            "3. Talk to friends, family, or a counselor.",
            "4. Take breaks and engage in hobbies you enjoy."
        ],
        'what is counseling': [
            "1. Counseling is a professional guidance process.",
            "2. It helps individuals resolve personal, social, or psychological issues.",
            "3. Counselors provide support, advice, and coping strategies.",
            "4. Sessions are confidential and tailored to individual needs."
        ]
    }
    # Check for FAQ match
    for question, answer_points in faq.items():
        if question in user_message:
            response = "<br>".join(answer_points)
            return jsonify({'response': response})
    # For any other question, provide a generic, point-wise answer
    if '?' in user_message or len(user_message.split()) > 2:
        generic_points = [
            "1. Thank you for your question!",
            "2. I am an AI assistant and will try to provide helpful information.",
            "3. Please provide more details for a specific answer.",
            "4. If your question is about mental health, I recommend consulting a professional counselor."
        ]
        response = "<br>".join(generic_points)
        return jsonify({'response': response})
    # Counseling logic for emotional keywords
    if 'stress' in user_message:
        ai_response = "It sounds like you're feeling stressed. Try taking deep breaths and a short walk."
    elif 'sad' in user_message or 'depressed' in user_message:
        ai_response = "I'm sorry you're feeling this way. Talking to a friend or counselor can help."
    elif 'happy' in user_message:
        ai_response = "That's great to hear! Keep enjoying the positive moments."
    elif 'help' in user_message:
        ai_response = "I'm here to help. Please tell me more about what's troubling you."
    else:
        ai_response = "Thank you for sharing. Can you tell me more about how you're feeling?"
    return jsonify({'response': ai_response})

if __name__ == '__main__':
    app.run(debug=True)
