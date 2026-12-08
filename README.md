# Flask Docker Project

A minimal Python Flask application packaged with Docker. The app listens on `0.0.0.0:5000` and exposes `/` and `/health`.

## Project structure

```text
flask-docker-project/
├── app/
│   └── app.py
├── .dockerignore
├── .gitignore
├── compose.yaml
├── Dockerfile
├── README.md
└── requirements.txt
```

## Prerequisites

- Docker Engine/Desktop (Docker Compose v2 is included with Docker Desktop and most current Docker installations)
- Git (only needed to clone the repository)

## 1. Clone the repository

```bash
git clone https://github.com/DeeptiBaghel-hub/flask-docker-project.git
cd flask-docker-project
```

## 2. Build the image

```bash
docker build -t flask-docker-app:latest .
```

## 3. Run the container

```bash
docker run -d --name flask-container -p 5000:5000 flask-docker-app:latest
```

If the container name is already in use, remove the old container first:

```bash
docker rm -f flask-container
```

## 4. Verify the application

Open <http://localhost:5000> in a browser, or run:

```bash
curl -i http://localhost:5000/
curl -i http://localhost:5000/health
```

The health endpoint should return HTTP 200 and `{"status":"healthy"}`.

Check container status and logs:

```bash
docker ps
docker logs flask-container
```

## Alternative: Docker Compose

Build and start:

```bash
docker compose up --build -d
```

Check status/logs and stop:

```bash
docker compose ps
docker compose logs -f
docker compose down
```

## Stop and clean up (docker run method)

```bash
docker stop flask-container
docker rm flask-container
```

To remove the image too:

```bash
docker rmi flask-docker-app:latest
```

## Run locally without Docker (optional)

```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python -m app.app
```

Then visit <http://localhost:5000>.
