from flask import Flask, render_template, request, redirect

app = Flask(__name__)

messages = ["Msg1", "Msg2", "Msg3"]

@app.route('/')
def index():
    return render_template('index.html', messages=messages)

@app.route('/delete/<int:id>')
def delete(id):
    if id < len(messages):
        messages.pop(id)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)