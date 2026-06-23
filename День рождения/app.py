from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Здесь можно изменить имя, если зовешь папу как-то иначе (например, Папуля)
    return render_template('index.html', name="Папа")

if __name__ == '__main__':
    # debug=True поможет сразу видеть изменения кода без перезапуска сервера
    app.run(debug=True)
