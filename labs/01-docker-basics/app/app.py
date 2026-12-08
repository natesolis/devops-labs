from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    name = os.environ.get('NAME', 'Docker Learner')
    return f'''
    <h1>Hello from Docker!</h1>
    <p>Welcome, {name}.</p>
    <p>This app is running inside a container.</p>
    <p>If you can see this, your Docker setup works!</p>
    '''

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
