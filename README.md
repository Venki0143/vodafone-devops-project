Vodafone DevOps Project – Event Streaming Microservice Platform

This project demonstrates building a real-time event-driven microservice architecture using modern DevOps tools.

The system simulates a telecom customer event processing platform where customer signup events are streamed through Kafka and processed by microservices.

Architecture Overview

Current architecture (after Day 2):

Client
   │
   ▼
Flask Customer API (Producer)
   │
   ▼
Kafka Event Stream
   │
   ▼
Consumer Service
   │
   ▼
Event Processing

Technologies used:

Python

Flask

Apache Kafka

Docker

Git

Kubernetes (Minikube)

Linux (Ubuntu)

Day 1 – DevOps Environment Setup

Day 1 focuses on setting up the development environment and building the first microservice.

Tasks Completed
1. Ubuntu VM Setup

A local Ubuntu development environment was created.

2. Install DevOps Tools

Installed:

Git
Python
Docker
kubectl
Minikube

Verify installations:

git --version
python3 --version
docker --version
kubectl version --client
minikube version
3. Create Project Repository
mkdir vodafone-devops-project
cd vodafone-devops-project
git init
4. Create Python Virtual Environment
python3 -m venv venv
source venv/bin/activate

Install dependencies:

pip install flask kafka-python
5. Create Flask Customer API

Project structure:

vodafone-devops-project
│
├── api
│   └── app.py

Flask API endpoint:

POST /customer/signup

Example request:

curl -X POST http://localhost:5000/customer/signup \
-H "Content-Type: application/json" \
-d '{"name":"Alice","plan":"5G"}'

API response:

{"message":"Customer signup received"}
6. Start Flask API
cd api
python3 app.py

Server runs at:

http://localhost:5000
Day 2 – Kafka Event Streaming Pipeline

Day 2 converts the simple API into an event-driven system.

Instead of processing requests directly, the API now publishes events to Kafka.

New Architecture
Client
   │
   ▼
Flask API (Producer)
   │
   ▼
Kafka Topic
   │
   ▼
Consumer Service
   │
   ▼
Event Processing
1. Kafka Infrastructure with Docker

Kafka and Zookeeper are started using Docker Compose.

File:

kafka/docker-compose.yml

Start services:

docker-compose up -d

Verify containers:

docker ps

Expected:

kafka
zookeeper
2. Create Kafka Topic

Create topic for customer events:

docker exec -it kafka kafka-topics \
--create \
--topic customer-events \
--bootstrap-server localhost:9092 \
--partitions 1 \
--replication-factor 1

Verify topic:

docker exec -it kafka kafka-topics \
--list \
--bootstrap-server localhost:9092

Expected output:

customer-events
3. Flask API as Kafka Producer

Updated API sends events to Kafka.

Example event:

{
 "event_type": "customer_signup",
 "data": {
   "name": "Alice",
   "plan": "5G"
 }
}
4. Kafka Consumer Microservice

Consumer service listens to the Kafka topic.

Location:

consumer/consumer.py

Run consumer:

python3 consumer.py

Output example:

Consumer started...
Received event:
{'event_type': 'customer_signup', 'data': {'name': 'Alice', 'plan': '5G'}}
Testing the Pipeline

Send request:

curl -X POST http://localhost:5000/customer/signup \
-H "Content-Type: application/json" \
-d '{"name":"Alice","plan":"5G"}'

Event flow:

Client
   │
   ▼
Flask API
   │
   ▼
Kafka Topic
   │
   ▼
Consumer Service
Project Structure
vodafone-devops-project
│
├── api
│   └── app.py
│
├── consumer
│   └── consumer.py
│
├── kafka
│   └── docker-compose.yml
│
├── kubernetes
├── terraform
└── monitoring
What This Project Demonstrates

This project demonstrates key DevOps and platform engineering concepts:

Microservices architecture

Event-driven systems

Kafka event streaming

Containerized infrastructure

Git version control

Local Kubernetes cluster
