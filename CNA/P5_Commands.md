# Practical 5 Commands — Create Docker Images And Containers

**Lab:** Practical 5: Create Docker Images And Containers And Run Containerized Applications  

**Cloud Native Architecture — Practical 5**  
Create a simple application, write a Dockerfile, build a Docker image, run a Docker container, test the containerized application, inspect images and containers, stop/remove containers, and clean up Docker resources safely.

---

## Prerequisites

Use a VM from Practical 2 or create a small Debian/Ubuntu VM (e2-small, 10GB disk). Connect via SSH.

---

## Step-by-Step Commands

### Step 1 — Create or open a Google Cloud VM

Use VM from Practical 2 or create small Debian/Ubuntu VM.

**Expected result:** A Linux VM is available and running.

---

### Step 2 — Connect to the VM using SSH

Open VM in console and click SSH button.

**Expected result:** You are connected to the VM terminal.

---

### Step 3 — Update package information on the VM

Run:

```bash
sudo apt update
```

**Expected result:** Package information is updated.

---

### Step 4 — Install Docker Engine on the VM if needed

Install Docker Engine from official Debian repository:

```bash
sudo apt install -y ca-certificates curl
# Install Docker repo
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
```

**Expected result:** Docker Engine is installed on the VM.

---

### Step 5 — Check Docker installation

Run:

```bash
docker --version
```

**Expected result:** Docker version is displayed.

---

### Step 6 — Check Docker is running

Run:

```bash
sudo docker info
```

**Expected result:** Docker system information is displayed.

---

### Step 7 — Optional permission setup for lab convenience

Run:

```bash
sudo usermod -aG docker $USER
```

Then exit and reconnect SSH.

**Expected result:** After reconnecting, Docker commands can run without `sudo`.

---

### Step 8 — Test Docker with hello-world

Run:

```bash
sudo docker run hello-world
```

**Expected result:** Docker prints a hello-world success message.

---

### Step 9 — Create a practical folder

Run:

```bash
mkdir cloudnative-docker-practical && cd cloudnative-docker-practical
```

**Expected result:** You are inside the practical folder.

---

### Step 10 — Create package.json

Create `package.json` with Node.js app metadata:

```json
{
  "name": "cloudnative-docker-app",
  "version": "1.0.0",
  "main": "server.js",
  "scripts": {
    "start": "node server.js"
  },
  "dependencies": {}
}
```

**Expected result:** `package.json` is created.

---

### Step 11 — Create server.js

Create `server.js` with simple HTTP server on port 3000:

```javascript
const http = require("http");

const port = 3000;

const server = http.createServer((req, res) => {
  res.writeHead(200, { "Content-Type": "text/plain" });
  res.end("Hello from Cloud Native Docker Practical 5\n");
});

server.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
```

**Expected result:** `server.js` is created.

---

### Step 12 — Create .dockerignore

Create `.dockerignore` excluding `.git`, `node_modules`, `.env`, keys:

```text
.git
node_modules
.env
*.key
*.pem
npm-debug.log
```

**Expected result:** `.dockerignore` is created.

---

### Step 13 — Create Dockerfile

Create `Dockerfile` with node:22-alpine, non-root user, EXPOSE 3000:

```dockerfile
FROM node:22-alpine

WORKDIR /app

COPY package.json ./
RUN npm install --omit=dev

COPY server.js ./

RUN addgroup -S appgroup && adduser -S appuser -G appgroup
USER appuser

EXPOSE 3000

CMD ["npm", "start"]
```

**Expected result:** `Dockerfile` is created.

---

### Step 14 — Understand the Dockerfile instructions

Review `FROM`, `WORKDIR`, `COPY`, `RUN`, `USER`, `EXPOSE`, `CMD` purposes.

**Expected result:** You can explain the purpose of each Dockerfile instruction.

---

### Step 15 — Build the Docker image

Run:

```bash
sudo docker build -t cloudnative-practical-5:1.0 .
```

**Expected result:** Docker image is built successfully.

---

### Step 16 — List Docker images

Run:

```bash
sudo docker images
```

**Expected result:** `cloudnative-practical-5` with tag `1.0` appears.

---

### Step 17 — Run the container

Run:

```bash
sudo docker run --name cloudnative-app -p 8080:3000 cloudnative-practical-5:1.0
```

**Expected result:** Application starts with message 'Server running on port 3000'.

---

### Step 18 — Test the application from inside the VM

In second SSH session run:

```bash
curl http://localhost:8080
```

**Expected result:** Output: `Hello from Cloud Native Docker Practical 5`

---

### Step 19 — Optional browser test from local machine

If instructed, open firewall port 8080 and browse `http://VM_EXTERNAL_IP:8080`.

**Expected result:** Browser displays application message only if firewall access is allowed.

---

### Step 20 — Stop the running container

Press `Ctrl+C` in the terminal running the container.

**Expected result:** The container stops.

---

### Step 21 — Run container in detached mode

Run:

```bash
sudo docker run -d --name cloudnative-app -p 8080:3000 cloudnative-practical-5:1.0
```

**Expected result:** Docker prints container ID and returns control.

---

### Step 22 — List running containers

Run:

```bash
sudo docker ps
```

**Expected result:** `cloudnative-app` appears in running container list.

---

### Step 23 — View container logs

Run:

```bash
sudo docker logs cloudnative-app
```

**Expected result:** Server startup log appears.

---

### Step 24 — Execute a command inside the container

Run:

```bash
sudo docker exec cloudnative-app node --version
```

**Expected result:** Node.js version is displayed.

---

### Step 25 — Inspect container configuration

Run:

```bash
sudo docker inspect cloudnative-app
```

**Expected result:** Container configuration details displayed in JSON.

---

### Step 26 — Stop the detached container

Run:

```bash
sudo docker stop cloudnative-app
```

**Expected result:** The container stops.

---

### Step 27 — List all containers

Run:

```bash
sudo docker ps -a
```

**Expected result:** `cloudnative-app` appears as stopped container.

---

### Step 28 — Remove the stopped container

Run:

```bash
sudo docker rm cloudnative-app
```

**Expected result:** Stopped container is removed.

---

### Step 29 — Run container with automatic cleanup

Run with `--rm` flag, test with curl, then Ctrl+C:

```bash
sudo docker run --rm --name cloudnative-app-temp -p 8080:3000 cloudnative-practical-5:1.0
```

**Expected result:** App runs and container is removed automatically after stopping.

---

### Step 30 — Tag the image with another tag

Run:

```bash
sudo docker tag cloudnative-practical-5:1.0 cloudnative-practical-5:latest
```

**Expected result:** Image has both `1.0` and `latest` tags.

---

### Step 31 — Check image history

Run:

```bash
sudo docker history cloudnative-practical-5:1.0
```

**Expected result:** Image layer history is displayed.

---

### Step 32 — Optional image scan

Run:

```bash
sudo docker scout quickview
# or
trivy image cloudnative-practical-5:1.0
```

**Expected result:** Scanner output appears if tool is installed.

---

### Step 33 — Remove image tags

Run:

```bash
sudo docker rmi cloudnative-practical-5:latest
sudo docker rmi cloudnative-practical-5:1.0
```

**Expected result:** Image tags are removed.

---

### Step 34 — Check Docker disk usage

Run:

```bash
sudo docker system df
```

**Expected result:** Docker disk usage summary appears.

---

### Step 35 — Clean up carefully

If allowed run:

```bash
sudo docker builder prune
```

**Expected result:** Unused build cache is cleaned if confirmed.

---

## Quick Command Reference

| Purpose | Command |
|---------|---------|
| Docker version | `docker --version` |
| Docker info | `sudo docker info` |
| Run hello-world | `sudo docker run hello-world` |
| Build image | `sudo docker build -t cloudnative-practical-5:1.0 .` |
| List images | `sudo docker images` |
| Run container | `sudo docker run --name cloudnative-app -p 8080:3000 cloudnative-practical-5:1.0` |
| Test app | `curl http://localhost:8080` |
| List containers | `sudo docker ps` <br> `sudo docker ps -a` |
| View logs | `sudo docker logs cloudnative-app` |
| Exec in container | `sudo docker exec cloudnative-app node --version` |
| Inspect container | `sudo docker inspect cloudnative-app` |
| Stop container | `sudo docker stop cloudnative-app` |
| Remove container | `sudo docker rm cloudnative-app` |
| Remove image | `sudo docker rmi cloudnative-practical-5:1.0` <br> `sudo docker rmi cloudnative-practical-5:latest` |
| Disk usage | `sudo docker system df` |
| Prune builder | `sudo docker builder prune` |

---

## Safety Note

Always remove containers and images after the practical. Do not leave unused Docker resources consuming disk space on the VM.
