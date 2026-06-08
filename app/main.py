from flask import Flask

app = Flask(__name__)


@app.route('/', methods=['GET'])
def hello_world():
    """Return a simple Hello World message."""
    return 'Hello World', 200


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint that returns 200 with no body."""
    return '', 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
