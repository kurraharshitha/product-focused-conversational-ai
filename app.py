import os
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
import openai

from intent.router import detect_intent
from memory.conversation_store import add, get
from validator.response_check import valid

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html", history=get())

@app.route("/web-chat", methods=["POST"])
def web_chat():
    user = request.form.get("message")

    if not user:
        return render_template("index.html", response="Please enter a message")

    add("user", user)

    messages = [{"role": "system", "content": SYSTEM}]
    messages.extend(get())

    try:
        res = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages,
            temperature=0.3
        )
        reply = res.choices[0].message.content
        if not valid(reply):
            reply = FALLBACK
    except:
        reply = FALLBACK

    add("assistant", reply)

    return render_template("index.html", history=get())


SYSTEM = open("prompts/system_prompt.txt").read()
FALLBACK = open("prompts/fallback_prompt.txt").read()

@app.route("/chat", methods=["POST"])
def chat():
    user = request.json.get("message", "")

    if not user:
        return jsonify({"response": FALLBACK})

    add("user", user)

    messages = [{"role": "system", "content": SYSTEM}]
    messages.extend(get())

    try:
        res = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages,
            temperature=0.3
        )
        reply = res.choices[0].message.content
        if not valid(reply):
            reply = FALLBACK
    except:
        reply = FALLBACK

    add("assistant", reply)

    return jsonify({"intent": detect_intent(user), "response": reply})

app.run(debug=True)
