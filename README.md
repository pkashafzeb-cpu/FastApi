# FastAPI Docker Project

## Overview
This project demonstrates how to build a simple REST API using FastAPI and run it inside a Docker container.

The API provides basic student-related endpoints and demonstrates application development, dependency management, and Dockerization.

## Technologies Used
- Python 3.11
- FastAPI
- Uvicorn
- Docker
- GitHub Codespaces

## Project Structure

```text
FastAPI-Docker-Project/
│
├── main.py
├── requirements.txt
└── Dockerfile
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Displays a welcome message |
| GET | `/students` | Returns a list of students |
| POST | `/students` | Accepts student information |

## Dockerization

The application is containerized using Docker.

### Build Docker Image

```bash
docker build -t student-api .
```

### Run Docker Container

```bash
docker run -d -p 8000:8000 --name student-container student-api
```

### Access the API

Open the following URL in your browser:

```text
http://localhost:8000/docs
```

The Swagger UI allows you to test the API endpoints.

## Learning Outcomes

Through this project, I learned:

- How to create REST API endpoints using FastAPI.
- How to manage Python dependencies.
- How to write a Dockerfile.
- How to build a Docker image.
- How to run an application inside a Docker container.
- How to test API endpoints using Swagger UI.

## Author

**Parkha Zeb**  
BS Computer Science Student  
GitHub: [@pkashafzeb-cpu](https://github.com/pkashafzeb-cpu)
