# Lab 01: Docker Basics

**Status:** Ready to run

## What You'll Learn
- What containers and images are (and why they matter in DevOps)
- How to write a Dockerfile
- Building an image and running a container
- Mapping ports and using volumes (basics)
- Using Docker Compose to define and run multi-container setups

## Prerequisites
- Docker Desktop installed (Windows/Mac) or Docker Engine + Docker Compose (Linux)
  - Verify with: `docker --version` and `docker compose version`
- Basic terminal/command-line knowledge

## The Sample App
A tiny Python web server that says "Hello from Docker!". We'll containerize it so it runs the same way everywhere.

## Step-by-Step Instructions

### 1. Explore the files
Look in this folder:
- `app/app.py` – the simple Python application
- `Dockerfile` – instructions to build the image
- `docker-compose.yml` – easy way to run it
- `requirements.txt` – Python dependencies

### 2. Build the Docker image
From this directory (`labs/01-docker-basics`):
```bash
docker build -t hello-docker .
```
This reads the Dockerfile and creates an image named `hello-docker`.

### 3. Run the container
```bash
docker run -p 5000:5000 hello-docker
```
- `-p 5000:5000` maps port 5000 on your machine to port 5000 in the container.
- Open http://localhost:5000 in your browser. You should see the greeting.

Stop the container with `Ctrl+C`.

### 4. Run in detached mode and check logs
```bash
docker run -d -p 5000:5000 --name my-hello hello-docker
docker logs my-hello
docker stop my-hello
docker rm my-hello
```

### 5. Use Docker Compose (recommended)
```bash
docker compose up --build
```
This builds and starts the service defined in `docker-compose.yml`. Stop with `Ctrl+C`, or use `docker compose down`.

### 6. Clean up
```bash
docker image rm hello-docker
docker system prune   # careful – removes unused images/containers
```

## Key Concepts
- **Image**: A blueprint (like a snapshot of a filesystem + app).
- **Container**: A running instance of an image.
- **Dockerfile**: Recipe that defines how to build the image.
- **Port mapping**: Lets traffic from your host reach the app inside the container.
- **Compose**: YAML file that describes how to run one or more containers together.

## Next Steps / Challenges
- Modify `app.py` to show your name, rebuild, and rerun.
- Add an environment variable and print it in the app.
- Try running a second container from the same image.

## Common Issues
- Port already in use → change the host port (`-p 8080:5000`)
- Permission errors on Linux → add your user to the docker group or use `sudo`
- Build fails → make sure you're in the correct directory and Docker is running

---

When you're comfortable, move on to Lab 02 (Kubernetes Intro) or experiment further with this one.
