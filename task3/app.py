from flask import Flask, render_template

app = Flask(__name__)

sections = {
    'home': {
        'title': 'Головна',
        'content': 'Ласкаво просимо на наш сайт про автомобілі. Тут ви можете знайти інформацію про різні марки автомобілів.'
    },
    'toyota': {
        'title': 'Тойота',
        'content': 'Тойота — японський виробник автомобілів, відомий своїми надійними та економними моделями, такими як Corolla, Camry та RAV4.'
    },
    'honda': {
        'title': 'Хонда',
        'content': 'Хонда — японський виробник автомобілів та мотоциклів, популярний за благодяря моделям Civic, Accord та CR-V.'
    },
    'renault': {
        'title': 'Рено',
        'content': 'Рено — французький виробник автомобілів, який пропонує різноманітні моделі від маленьких городських машин до сімейних фургонов.'
    }
}

@app.route('/')
def home():
    return render_template('section.html', section=sections['home'])

@app.route('/toyota')
def toyota():
    return render_template('section.html', section=sections['toyota'])

@app.route('/honda')
def honda():
    return render_template('section.html', section=sections['honda'])

@app.route('/renault')
def renault():
    return render_template('section.html', section=sections['renault'])

if __name__ == '__main__':
    app.run(debug=True)