from flask import Flask
import time

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello from the Local VM"

@app.route('/stress')
def stress():
    end_time = time.time() + 15
    while time.time() < end_time:
        _ = 2 ** 10000 
    return "CPU Stress test completed."

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)