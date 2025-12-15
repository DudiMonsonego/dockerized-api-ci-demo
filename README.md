# dockerized-api-ci-demo

A small but production-oriented backend project demonstrating how to build,
containerize, and automatically validate a REST API using Docker and CI.

The focus of this project is not feature richness, but **clean structure,
reliable execution, and real-world development practices**.

---

## 🚀 What This Project Demonstrates

- Building a REST API with Flask
- Containerizing the application using Docker
- Running the service locally with Docker Compose
- Exposing multiple API endpoints
- Automated validation using GitHub Actions (CI)
- Smoke testing a live container during CI

---

## 🧩 Tech Stack

- **Python / Flask** – Backend API
- **SQLite** – Lightweight persistence
- **Docker** – Containerization
- **Docker Compose** – Local orchestration
- **GitHub Actions** – Continuous Integration (CI)

---

## 🔀 API Endpoints

| Method | Endpoint        | Description                          |
|------|-----------------|--------------------------------------|
| GET  | `/api/status`   | Health check endpoint                |
| GET  | `/api/quote`    | Returns a random quote from the DB   |

---

## 🐳 Running Locally

### Prerequisites
- Docker
- Docker Compose

### Run the application
```bash
docker-compose up --build
