from flask import Flask, request, jsonify
from kafka import KafkaProducer
import json

app = Flask(__name__)

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

@app.route('/customer/signup', methods=['POST'])
def signup():

    data = request.json

    event = {
        "event_type": "customer_signup",
        "data": data
    }

    producer.send("customer-events", event)

    return jsonify({"status": "event sent to kafka"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
