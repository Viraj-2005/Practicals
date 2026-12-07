# Practical 7 Commands — Design and Deploy Microservices Using Cloud Run

**Lab:** Practical 7: Cloud Run Functions: Qwik Start  

**Cloud Native Computing — Practical 7**  
Design and deploy a two-service microservices application (public frontend + private backend) on Google Cloud Run.

> ⚠️ **Important:** Cloud Run can create charges based on requests, CPU, memory, networking, and container image storage. Keep the practical small, avoid unnecessary public access, and delete resources after completion.

---

## Phase 1 — Setup

```bash
gcloud auth list
gcloud config get-value project

export REGION=us-central1
export PROJECT_ID=$(gcloud config get-value project)

gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable artifactregistry.googleapis.com

mkdir cloudnative-microservices-practical
cd cloudnative-microservices-practical
```

---

## Phase 2 — Backend Service (Private)

```bash
mkdir backend
cd backend

cat > package.json <<'EOF'
{
  "name": "cloudnative-backend",
  "version": "1.0.0",
  "main": "server.js",
  "scripts": {
     "start": "node server.js"
  },
  "dependencies": {}
}
EOF

cat > server.js <<'EOF'
const http = require("http");

const port = process.env.PORT || 8080;

const server = http.createServer((req, res) => {
  if (req.url === "/health") {
    res.writeHead(200, { "Content-Type": "text/plain" });
    res.end("ok");
    return;
  }

  res.writeHead(200, { "Content-Type": "application/json" });
  res.end(JSON.stringify({
    service: "backend",
    message: "Hello from private backend microservice"
  }));
});

server.listen(port, () => {
  console.log(`Backend service listening on port ${port}`);
});
EOF

cat > Dockerfile <<'EOF'
FROM node:22-alpine

WORKDIR /app
COPY package.json ./
RUN npm install --omit=dev

COPY server.js ./

RUN addgroup -S appgroup && adduser -S appuser -G appgroup
USER appuser

EXPOSE 8080

CMD ["npm", "start"]
EOF

cat > .dockerignore <<'EOF'
.git
node_modules
.env
*.key
*.pem
npm-debug.log
EOF

gcloud run deploy cloudnative-backend \
  --source . \
  --region $REGION \
  --no-allow-unauthenticated

export BACKEND_URL=$(gcloud run services describe cloudnative-backend \
  --region $REGION \
  --format='value(status.url)')

echo $BACKEND_URL
```

---

## Phase 3 — Frontend Service (Public)

```bash
cd ..

mkdir frontend
cd frontend

cat > package.json <<'EOF'
{
  "name": "cloudnative-frontend",
  "version": "1.0.0",
  "main": "server.js",
  "scripts": {
     "start": "node server.js"
  },
  "dependencies": {
     "google-auth-library": "latest"
  }
}
EOF

cat > server.js <<'EOF'
const http = require("http");
const { GoogleAuth } = require("google-auth-library");

const port = process.env.PORT || 8080;
const backendUrl = process.env.BACKEND_URL;

async function callBackend() {
  if (!backendUrl) {
    return "BACKEND_URL is not configured";
  }

    const auth = new GoogleAuth();
    const client = await auth.getIdTokenClient(backendUrl);
    const response = await client.request({ url: backendUrl });
    return JSON.stringify(response.data);
}

const server = http.createServer(async (req, res) => {
  if (req.url === "/health") {
    res.writeHead(200, { "Content-Type": "text/plain" });
    res.end("ok");
    return;
  }

  try {
    const backendResponse = await callBackend();
    res.writeHead(200, { "Content-Type": "text/plain" });
    res.end(`Frontend received response from backend:\n${backendResponse}\n`);
  } catch (error) {
    console.error(error);
    res.writeHead(500, { "Content-Type": "text/plain" });
    res.end("Frontend could not call backend. Check IAM and BACKEND_URL.\n");
  }
});

server.listen(port, () => {
  console.log(`Frontend service listening on port ${port}`);
});
EOF

cat > Dockerfile <<'EOF'
FROM node:22-alpine

WORKDIR /app

COPY package.json ./
RUN npm install --omit=dev

COPY server.js ./

RUN addgroup -S appgroup && adduser -S appuser -G appgroup
USER appuser

EXPOSE 8080

CMD ["npm", "start"]
EOF

cat > .dockerignore <<'EOF'
.git
node_modules
.env
*.key
*.pem
npm-debug.log
EOF

gcloud iam service-accounts create cloudnative-frontend-sa \
  --display-name="Cloud Native Frontend Service Account"

export FRONTEND_SA=cloudnative-frontend-sa@$PROJECT_ID.iam.gserviceaccount.com
echo $FRONTEND_SA

gcloud run services add-iam-policy-binding cloudnative-backend \
  --region $REGION \
  --member="serviceAccount:$FRONTEND_SA" \
  --role="roles/run.invoker"

gcloud run deploy cloudnative-frontend \
  --source . \
  --region $REGION \
  --service-account $FRONTEND_SA \
  --set-env-vars BACKEND_URL=$BACKEND_URL \
  --allow-unauthenticated

export FRONTEND_URL=$(gcloud run services describe cloudnative-frontend \
  --region $REGION \
  --format='value(status.url)')

echo $FRONTEND_URL
```

---

## Phase 4 — Test

```bash
curl $FRONTEND_URL
curl $BACKEND_URL
```

---

## Phase 5 — Monitor

```bash
gcloud run services list --region $REGION

gcloud run services logs read cloudnative-frontend \
  --region $REGION \
  --limit=20

gcloud run services logs read cloudnative-backend \
  --region $REGION \
  --limit=20

gcloud run services describe cloudnative-frontend --region $REGION
gcloud run services describe cloudnative-backend --region $REGION
```

---

## Phase 6 — Clean Up

```bash
gcloud run services delete cloudnative-frontend \
  --region $REGION

gcloud run services delete cloudnative-backend \
  --region $REGION

gcloud iam service-accounts delete $FRONTEND_SA

gcloud run services list --region $REGION
```

---

## Quick Reference Table

| Purpose | Command |
|---------|---------|
| Check account/project | `gcloud auth list` <br> `gcloud config get-value project` |
| Set region & project | `export REGION=<region>` <br> `export PROJECT_ID=$(gcloud config get-value project)` |
| Enable APIs | `gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com` |
| Deploy backend | `gcloud run deploy cloudnative-backend --source . --region $REGION --no-allow-unauthenticated` |
| Get backend URL | `gcloud run services describe cloudnative-backend --region $REGION --format='value(status.url)'` |
| Create service account | `gcloud iam service-accounts create cloudnative-frontend-sa --display-name="..."` |
| Grant invoker role | `gcloud run services add-iam-policy-binding cloudnative-backend --region $REGION --member="serviceAccount:$FRONTEND_SA" --role="roles/run.invoker"` |
| Deploy frontend | `gcloud run deploy cloudnative-frontend --source . --region $REGION --service-account $FRONTEND_SA --set-env-vars BACKEND_URL=$BACKEND_URL --allow-unauthenticated` |
| List services | `gcloud run services list --region $REGION` |
| View logs | `gcloud run services logs read <service> --region $REGION --limit=20` |
| Delete service | `gcloud run services delete <service> --region $REGION` |
| Delete service account | `gcloud iam service-accounts delete $FRONTEND_SA` |
