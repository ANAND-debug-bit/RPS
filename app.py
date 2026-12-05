import os 
from datetime import timedelta

from flask import Flask, render_template, request, session
import game

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY" , "dev-only-change-me")
app.permanent_session_lifetime = timedelta(days=30)

def initialize_session():
    session.permanent = True
    session.setdefault("user_score" , 0)
    session.setdefault("ai_score" , 0)
    session.setdefault("tie_round" , 0)
    session.setdefault("user_move_count" , {
        "rock": 0,
        "paper": 0,
        "scissors": 0
})

@app.route('/reset')
def reset():
    session.clear()
    return render_template('reset.html')