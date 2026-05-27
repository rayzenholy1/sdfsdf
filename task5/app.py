from flask import Flask, render_template, request

app = Flask(__name__)

headphones = {
    'budslive': {
        'name': 'Samsung Galaxy Buds Live',
        'description': 'Беспроводные наушники с открытым типом и активным шумоподавлением. Уникальная форма в виде бобов обеспечивает комфортную посадку.'
    },
    'airpods': {
        'name': 'Apple AirPods',
        'description': 'Беспроводные наушники от Apple с чипом H1, быстрым подключением и длительной работой от аккумулятора.'
    },
    'sony1000xm4': {
        'name': 'Sony WH-1000XM4',
        'description': 'Наушники с industry-leading шумоподавлением, отличным звуком и комфортной посадкой.'
    }
}

@app.route('/')
def index():
    model = request.args.get('model', '').lower()
    info = headphones.get(model)
    if info:
        return render_template('headphone.html', model_info=info)
    else:
        return f'Модель наушников "{model}" не знайдена. Доступні моделі: {", ".join(headphones.keys())}', 404

if __name__ == '__main__':
    app.run(debug=True)