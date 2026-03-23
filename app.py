from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return 'Kubernetes Deployed App'

@app.route('/health')
def health():
    # This is perfect for a Kubernetes Liveness/Readiness probe
    return {'status': 'healthy'}, 200

if __name__ == '__main__':
    # host='0.0.0.0' is essential for the container to be reachable
    app.run(host='0.0.0.0', port=5000)
