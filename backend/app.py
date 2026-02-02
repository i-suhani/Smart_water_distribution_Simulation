from flask import Flask, jsonify
from simulation import run_simulation

app = Flask(__name__)

@app.route("/simulate")
def simulate():
    data = run_simulation()
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
