from flask import Flask

app = Flask(__name__)

@app.route('/get', methods=['GET'])
def get_file():
    try:
        with open('/winner.txt', 'r') as f:
            content = f.read()
        return content, 200
    except FileNotFoundError:
        return "File not found.", 404

if __name__ == '__main__':
    app.run(debug=True)