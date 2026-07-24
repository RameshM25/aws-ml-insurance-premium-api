# 🛡️ End-to-End ML Insurance Premium Predictor

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.25+-FF4B4B.svg?logo=streamlit)](https://streamlit.io/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg?logo=docker)](https://www.docker.com/)
[![AWS EC2](https://img.shields.io/badge/AWS-EC2-FF9900.svg?logo=amazon-aws)](https://aws.amazon.com/ec2/)

An end-to-end Machine Learning microservice that calculates personalized insurance premiums based on customer health profiles. Deployed live on AWS using Docker Compose.

## 🚀 Live Demo

- **Frontend (Streamlit UI):** [http://3.110.122.123:8501](http://3.110.122.123:8501)
- **Backend (FastAPI Swagger Docs):** [http://3.110.122.123:8000/docs](http://3.110.122.123:8000/docs)

*(Note: The live server is running on AWS EC2. If the links are down, the AWS instance may be paused to conserve free-tier resources.)*

---

## 🧠 Business Value & Features
This project simulates a real-world MLOps pipeline for an insurance firm, allowing agents to input customer data and receive instant, AI-driven risk assessments.

*   **Real-time Inference:** FastAPI backend processes JSON payloads instantly.
*   **Risk Categorization:** Automatically flags users as `LOW`, `MEDIUM`, or `HIGH` risk based on custom logic (Age, BMI, Smoking status, Income).
*   **Explainable AI:** Returns specific "Risk Factors Identified" so agents can justify the premium cost to the customer.
*   **Interactive UI:** Streamlit frontend allows non-technical users to query the ML model without writing code.

## 🏗️ Architecture & Tech Stack

This project uses a containerized microservices architecture to ensure seamless deployment across environments.

*   **Machine Learning / Backend:** `FastAPI`, `Uvicorn`, `Pydantic` (Data Validation)
*   **Frontend:** `Streamlit`, `Requests`
*   **Containerization:** `Docker`, `Docker Compose`, `Docker Hub`
*   **Cloud Deployment:** `AWS EC2` (Ubuntu Server), Security Groups (Ports 8000, 8501)

---

## 💻 Local Setup & Development

### Prerequisites
* [Docker](https://docs.docker.com/get-docker/) and Docker Compose installed.

### Installation

Clone the repository and launch the microservices via Docker Compose:

```bash
git clone [https://github.com/RameshM25/aws-ml-insurance-premium-api.git](https://github.com/RameshM25/aws-ml-insurance-premium-api.git)
cd aws-ml-insurance-premium-api
docker-compose up --build -d

Local Access Points
Once the containers are running, the services are exposed on the following ports:

    Streamlit UI: http://localhost:8501

    FastAPI Backend: http://localhost:8000

    Interactive API Docs (Swagger): http://localhost:8000/docs

👨‍💻 Created By
Ramesh Mourya

Applied AI Engineer focused on building intelligent systems using modern Agentic AI frameworks.

    Interests: Agentic AI, CrewAI, LangGraph, AI Automation, LLM Applications
    Connect: GitHub
  