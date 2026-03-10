from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/customer/signup", methods=["POST"])
def signup():

    data = request.json

    event = {
        "customer_id": data.get("customer_id"),
        "event": "SIGNUP"
    }

    print("Customer event received:", event)

    return jsonify({
        "status": "event processed",
        "data": event
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
