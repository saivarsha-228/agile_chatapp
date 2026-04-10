from flask import Flask, render_template

app = Flask(__name__)

messages = ["Hello", "Welcome to Chat App"]

@app.route('/')
def index():
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)