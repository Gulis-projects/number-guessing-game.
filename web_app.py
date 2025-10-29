from flask import Flask, render_template_string, request, session, redirect, url_for
from game_logic import NumberGuessGame

app = Flask(__name__)
app.secret_key = 'supersecretkey'

template = '''
<!doctype html>
<title>Number Guess Game</title>
<h2>Guess the Number!</h2>
<form method="post" action="/guess">
  <input name="guess" type="number" min="1" max="100" required>
  <input type="submit" value="Guess">
</form>
<p>{{ message }}</p>
<a href="/reset">Start New Game</a>
'''

@app.before_request
def setup_game():
    if 'game' not in session:
        game = NumberGuessGame()
        session['secret'] = game.secret
        session['attempts'] = 0

@app.route('/', methods=['GET'])
def home():
    return render_template_string(template, message="")

@app.route('/guess', methods=['POST'])
def guess():
    from random import randint
    guess = int(request.form['guess'])
    secret = session['secret']
    session['attempts'] += 1
    if guess < secret:
        msg = "Too low! Try a higher number."
    elif guess > secret:
        msg = "Too high! Try a lower number."
    else:
        msg = f"Correct! You guessed it in {session['attempts']} attempts."
    return render_template_string(template, message=msg)

@app.route('/reset')
def reset():
    session.clear()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
