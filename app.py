from flask import Flask, render_template

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    # Просто віддаємо HTML сторінку
    return render_template('index.html')

@app.route('/success', methods=['GET'])
def success():
    # Сторінка дякуємо, куди redirect-ить скрипт (опціонально)
    return render_template('index.html', message="Вашу пошту успішно видалено з розсилки.", success=True)

if __name__ == '__main__':
    app.run(debug=True)