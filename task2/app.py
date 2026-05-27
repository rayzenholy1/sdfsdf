from flask import Flask, render_template

app = Flask(__name__)

translations = {
    'en': "We are the champions, my friends\nAnd we'll keep on fighting till the end",
    'fr': "Nous sommes les champions, mes amis\nEt nous continuerons à combattre jusqu'à la fin",
    'de': "Wir sind die Champions, meine Freunde\nUnd wir werden weiterkämpfen bis zum Ende",
    'es': "Somos los campeones, mis amigos\nY seguiremos luchando hasta el fin"
}

@app.route('/')
def index():
    return render_template('index.html', line=translations['en'], lang='en')

@app.route('/fr')
def french():
    return render_template('index.html', line=translations['fr'], lang='fr')

@app.route('/de')
def german():
    return render_template('index.html', line=translations['de'], lang='de')

@app.route('/es')
def spanish():
    return render_template('index.html', line=translations['es'], lang='es')

if __name__ == '__main__':
    app.run(debug=True)