from flask import Flask, render_template, request, jsonify
from chatbot import generate_reply
from auth import login_user
from database import save_chat

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/chat', methods=['POST'])
def chat():

    user_message = request.json['message']

    bot_reply = generate_reply(user_message)

    save_chat(user_message, bot_reply)

    return jsonify({
        'reply': bot_reply
    })

@app.route('/auth', methods=['POST'])
def auth():

    data = request.json

    result = login_user(data['username'], data['password'])

    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)