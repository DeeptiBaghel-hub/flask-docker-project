# Commands to Build and Run the Flask Docker App

Run these commands in a terminal (with Git and Docker Desktop/Engine installed).

## 1. Clone the GitHub repository

```bash
git clone https://github.com/DeeptiBaghel-hub/flask-docker-project.git
cd flask-docker-project
```

If you already cloned the repository, just enter its folder:

```bash
cd flask-docker-project
git pull origin main
```

## 2. Build the Docker image

```bash
docker build -t flask-docker-app .
```

## 3. Start the container

Option A — Docker Compose (recommended):

```bash
docker compose up --build -d
```

Option B — run the image directly (use this instead of Option A):

```bash
docker run -d --name flask-container -p 5000:5000 flask-docker-app
```

Do not run both options at the same time because both try to use host port 5000.

## 4. Check the container and application

```bash
docker ps
docker logs flask-container
curl http://localhost:5000
curl http://localhost:5000/health
```

Expected home-page response:

```text
Flask Application Running Successfully in Docker!
```

Expected health response:

```json
{"status":"healthy"}
```

Open these addresses in a browser if preferred:

- http://localhost:5000
- http://localhost:5000/health

## 5. Stop and remove the container

For Docker Compose:

```bash
docker compose down
```

For the direct `docker run` option:

```bash
docker stop flask-container
docker rm flask-container
```

## 6. Optional: run Flask locally without Docker

```bash
python -m venv .venv
```

Activate the virtual environment:

Linux/macOS:
```bash
source .venv/bin/activate
```

Windows PowerShell:
```powershell
.venv\\Scripts\\Activate.ps1
```

Install dependencies and start the app:

```bash
pip install -r requirements.txt
python -m app.app
```

Then visit http://localhost:5000.

## Troubleshooting

- If port 5000 is already in use, stop the other process/container or change the host side of the port mapping (for example, `-p 5001:5000`) and visit http://localhost:5001.
- If Docker commands are not recognized, install/start Docker Desktop (Windows/macOS) or the Docker Engine (Linux).
- To rebuild after changing source files, run `docker compose up --build -d`.
