from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    song_line = "We are the champions, my friends\nAnd we'll keep on fighting till the end"
    return render_template('index.html', line=song_line)

if __name__ == '__main__':
    app.run(debug=True)