from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

ukrainian_days = {
    0: 'Понеділок',
    1: 'Вівторок',
    2: 'Середа',
    3: 'Четвер',
    4: 'П\'ятниця',
    5: 'Субота',
    6: 'Неділя'
}

# Background colors for each day (just for demo)
day_colors = {
    0: '#ffebee',  # light red
    1: '#fff3e0',  # light orange
    2: '#fff8e1',  # light yellow
    3: '#e8f5e9',  # light green
    4: '#e3f2fd',  # light blue
    5: '#f3e5f5',  # light purple
    6: '#fce4ec'   # light pink
}

@app.route('/')
def day_of_week():
    today = datetime.today().weekday()  # Monday 0
    day_name = ukrainian_days[today]
    color = day_colors[today]
    return render_template('day.html', day=day_name, color=color)

if __name__ == '__main__':
    app.run(debug=True)