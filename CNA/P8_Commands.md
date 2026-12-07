# Practical 8 Commands — Automate Build and Deployment Pipeline

**Lab:** Practical 8: Google Kubernetes Engine Pipeline using Cloud Build  

**Cloud Native Computing — Practical 8**  
Automate the build and deployment of a containerized application using Google Cloud Build, Artifact Registry, and Cloud Run.

> ⚠️ **Important:** Cloud Build, Artifact Registry, Cloud Run, and stored container images can create cloud charges. Keep the application small, avoid unnecessary builds, and clean up resources after the practical.

---

## Phase 1 — Setup

### Step 1 — Open Google Cloud Console

Open Google Cloud Console in your browser and sign in with your assigned Google Cloud account.

- URL: `https://console.cloud.google.com`
- Use the assigned project because this practical creates build, registry, and deployment resources.

**Expected result:** Google Cloud Console opens successfully.

---

### Step 2 — Select the Correct Project

Use the project selector and choose the project assigned for this practical.

Cloud Build and Cloud Run commands use the selected project. Wrong project selection causes deployment and billing confusion.

**Expected result:** The correct project is selected.

---

### Step 3 — Open Cloud Shell

Open Cloud Shell from the Google Cloud Console.

Cloud Shell includes `gcloud` and useful command-line tools, so you do not need local setup.

**Expected result:** Cloud Shell terminal opens.

---

### Step 4 — Check Active Account and Project

Run the following commands to confirm which account and project will be used:

```bash
gcloud auth list
gcloud config get-value project
```

Always verify account and project before running pipeline commands.

**Expected result:** Correct account and project are displayed.

---

### Step 5 — Set Environment Variables

Set variables to reduce typing mistakes and make commands easier to understand:

```bash
export PROJECT_ID=$(gcloud config get-value project)
export REGION=us-central1
export REPOSITORY=cloudnative-pipeline-repo
export SERVICE=cloudnative-pipeline-app
```

Replace `us-central1` with your assigned region if required.

**Expected result:** Project, region, repository, and service variables are set.

---

### Step 6 — Enable Required APIs

Enable Cloud Build, Cloud Run, and Artifact Registry APIs before using these services:

```bash
gcloud services enable cloudbuild.googleapis.com
gcloud services enable run.googleapis.com
gcloud services enable artifactregistry.googleapis.com
```

**Expected result:** Required APIs are enabled or already enabled.

---

## Phase 2 — Infrastructure & IAM

### Step 7 — Create an Artifact Registry Repository

Create a Docker repository in Artifact Registry to store the Docker image created by Cloud Build:

```bash
gcloud artifacts repositories create $REPOSITORY \
  --repository-format=docker \
  --location=$REGION \
  --description="Repository for Cloud Native Practical 8"
```

**Expected result:** Docker repository is created in Artifact Registry.

---

### Step 8 — Create a Runtime Service Account for Cloud Run

Create the identity used by the Cloud Run application at runtime:

```bash
gcloud iam service-accounts create cloudrun-practical-runtime-sa \
  --display-name="Cloud Run Practical Runtime Service Account"
```

A dedicated identity is better than relying on broad default identities.

**Expected result:** Runtime service account is created.

---

### Step 9 — Store Runtime Service Account Email

```bash
export RUNTIME_SA=cloudrun-practical-runtime-sa@$PROJECT_ID.iam.gserviceaccount.com
echo $RUNTIME_SA
```

**Expected result:** Runtime service account email is displayed.

---

### Step 10 — Create a Cloud Build Service Account

Create the identity used by Cloud Build to build, push, and deploy:

```bash
gcloud iam service-accounts create cloudbuild-practical-sa \
  --display-name="Cloud Build Practical Service Account"
```

Using a user-specified service account follows current least-privilege guidance.

**Expected result:** Cloud Build practical service account is created.

---

### Step 11 — Store Build Service Account Email

```bash
export BUILD_SA=cloudbuild-practical-sa@$PROJECT_ID.iam.gserviceaccount.com
echo $BUILD_SA
```

**Expected result:** Build service account email is displayed.

---

### Step 12 — Grant Required Roles to Build Service Account

Grant the build service account permissions to deploy to Cloud Run, push images, write logs, and act as the runtime service account:

```bash
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:$BUILD_SA" \
  --role="roles/run.admin"

gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:$BUILD_SA" \
  --role="roles/artifactregistry.writer"

gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:$BUILD_SA" \
  --role="roles/logging.logWriter"

gcloud iam service-accounts add-iam-policy-binding $RUNTIME_SA \
  --member="serviceAccount:$BUILD_SA" \
  --role="roles/iam.serviceAccountUser"
```

In production, these permissions should be scoped as tightly as possible.

**Expected result:** Required IAM bindings are added.

---

## Phase 3 — Application Code

### Step 13 — Create Application Folder

```bash
mkdir cloudnative-pipeline-app
cd cloudnative-pipeline-app
```

**Expected result:** Application folder is created and opened.

---

### Step 14 — Create package.json

```bash
cat > package.json <<'EOF'
{
  "name": "cloudnative-pipeline-app",
  "version": "1.0.0",
  "main": "server.js",
  "scripts": {
     "start": "node server.js",
     "test": "node test.js"
  },
  "dependencies": {}
}
EOF
```

`package.json` defines application scripts. The test script will be run in the pipeline.

**Expected result:** `package.json` is created.

---

### Step 15 — Create server.js

```bash
cat > server.js <<'EOF'
const http = require("http");

const port = process.env.PORT || 8080;

const server = http.createServer((req, res) => {
  if (req.url === "/health") {
    res.writeHead(200, { "Content-Type": "text/plain" });
    res.end("ok");
    return;
  }

  res.writeHead(200, { "Content-Type": "text/plain" });
  res.end("Hello from automated Cloud Build and Cloud Run pipeline\n");
});

server.listen(port, () => {
  console.log(`Pipeline app listening on port ${port}`);
});
EOF
```

This simple Node.js application listens on the `PORT` environment variable, which is required for Cloud Run portability.

**Expected result:** `server.js` is created.

---

### Step 16 — Create a Simple Test File

```bash
cat > test.js <<'EOF'
const fs = require("fs");

if (!fs.existsSync("server.js")) {
  console.error("server.js not found");
  process.exit(1);
}

console.log("Basic test passed: server.js exists");
EOF
```

This is a simple test step so the pipeline demonstrates build validation before deployment.

**Expected result:** `test.js` is created.

---

### Step 17 — Create Dockerfile

```bash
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
```

The Dockerfile builds a small container image and runs the application as a non-root user.

**Expected result:** `Dockerfile` is created.

---

### Step 18 — Create .dockerignore

```bash
cat > .dockerignore <<'EOF'
.git
node_modules
.env
*.key
*.pem
npm-debug.log
EOF
```

`.dockerignore` keeps unnecessary and sensitive files out of the Docker build context.

**Expected result:** `.dockerignore` is created.

---

## Phase 4 — Pipeline Configuration

### Step 19 — Create cloudbuild.yaml

```bash
cat > cloudbuild.yaml <<'EOF'
substitutions:
  _REGION: us-central1
  _REPOSITORY: cloudnative-pipeline-repo
  _SERVICE: cloudnative-pipeline-app

steps:
  - name: node:22-alpine
    entrypoint: npm
    args: ["test"]

  - name: gcr.io/cloud-builders/docker
    args:
      - "build"
      - "-t"
      - "${_REGION}-docker.pkg.dev/${PROJECT_ID}/${_REPOSITORY}/${_SERVICE}:${SHORT_SHA}"
      - "."

  - name: gcr.io/cloud-builders/docker
    args:
      - "push"
      - "${_REGION}-docker.pkg.dev/${PROJECT_ID}/${_REPOSITORY}/${_SERVICE}:${SHORT_SHA}"

  - name: gcr.io/google.com/cloudsdktool/cloud-sdk:slim
    entrypoint: gcloud
    args:
      - "run"
      - "deploy"
      - "${_SERVICE}"
      - "--image=${_REGION}-docker.pkg.dev/${PROJECT_ID}/${_REPOSITORY}/${_SERVICE}:${SHORT_SHA}"
      - "--region=${_REGION}"
      - "--service-account=${_RUNTIME_SA}"
      - "--allow-unauthenticated"

images:
  - "${_REGION}-docker.pkg.dev/${PROJECT_ID}/${_REPOSITORY}/${_SERVICE}:${SHORT_SHA}"

options:
  logging: CLOUD_LOGGING_ONLY
EOF
```

`cloudbuild.yaml` defines the automated pipeline: run test, build image, push image, and deploy to Cloud Run. The `_RUNTIME_SA` value is supplied later through the `gcloud builds submit` substitutions flag.

**Expected result:** `cloudbuild.yaml` is created.

---

### Step 20 — Confirm Runtime Service Account Variable

```bash
echo $RUNTIME_SA
```

The runtime service account is passed into Cloud Build as the `_RUNTIME_SA` substitution when the build runs.

**Expected result:** The runtime service account email is displayed.

---

### Step 21 — Review cloudbuild.yaml

```bash
cat cloudbuild.yaml
```

Always review pipeline files before running them because they can create or modify cloud resources.

**Expected result:** The Cloud Build configuration is displayed.

---

## Phase 5 — Run the Pipeline

### Step 22 — Run the Pipeline Manually

Run Cloud Build manually with the build service account and substitutions:

```bash
gcloud builds submit \
  --config=cloudbuild.yaml \
  --service-account=projects/$PROJECT_ID/serviceAccounts/$BUILD_SA \
  --substitutions=_REGION=$REGION,_REPOSITORY=$REPOSITORY,_SERVICE=$SERVICE,_RUNTIME_SA=$RUNTIME_SA
```

Cloud Build runs the test, builds the image, pushes it to Artifact Registry, and deploys it to Cloud Run.

**Expected result:** Cloud Build completes successfully and deploys the application.

---

### Step 23 — View Build History

```bash
gcloud builds list --limit=5
```

**Expected result:** Recent builds are listed.

---

### Step 24 — Get Cloud Run Service URL

```bash
export SERVICE_URL=$(gcloud run services describe $SERVICE \
  --region=$REGION \
  --format='value(status.url)')

echo $SERVICE_URL
```

**Expected result:** Cloud Run service URL is displayed.

---

### Step 25 — Test the Deployed Application

```bash
curl $SERVICE_URL
```

**Expected result:** The response says:
```
Hello from automated Cloud Build and Cloud Run pipeline
```

---

## Phase 6 — Verify

### Step 26 — View Cloud Run Service

```bash
gcloud run services list --region=$REGION
```

**Expected result:** `cloudnative-pipeline-app` appears in the list.

---

### Step 27 — View Artifact Registry Images

```bash
gcloud artifacts docker images list \
  $REGION-docker.pkg.dev/$PROJECT_ID/$REPOSITORY
```

**Expected result:** The application image appears in Artifact Registry.

---

### Step 28 — View Cloud Run Logs

```bash
gcloud run services logs read $SERVICE \
  --region=$REGION \
  --limit=20
```

Logs help verify that the deployed service is receiving requests.

**Expected result:** Recent Cloud Run logs are displayed.

---

## Phase 7 — Optional Concepts

### Step 29 — Repository Trigger Concept

In real projects, the pipeline can run automatically when code is pushed to a Git repository.

High-level trigger steps:
1. Store the project in GitHub or another supported repository.
2. Connect the repository to Cloud Build.
3. Create a Cloud Build trigger.
4. Select the branch pattern, such as `main`.
5. Select `cloudbuild.yaml` as the build configuration.
6. Select a user-specified build service account.
7. Push code to the branch and watch the trigger run.

Manual builds are good for learning. Triggers make CI/CD automatic in real projects.

---

### Step 30 — Optional Pipeline Failure Test

Edit `test.js` and intentionally make it fail:

```bash
cat > test.js <<'EOF'
process.exit(1);
EOF
```

Run the build again. A good pipeline should stop if tests fail. This protects production from bad changes.

**Expected result:** Cloud Build fails during the test step and does not deploy.

**Important:** Undo the failure after testing if you continue using the files.

---

## Phase 8 — Clean Up

### Step 31 — Delete Cloud Run Service

```bash
gcloud run services delete $SERVICE \
  --region=$REGION
```

Confirm when asked.

Delete the deployed service after the lab to avoid keeping unused public services.

**Expected result:** Cloud Run service is deleted.

---

### Step 32 — Delete Artifact Registry Repository

```bash
gcloud artifacts repositories delete $REPOSITORY \
  --location=$REGION
```

Confirm when asked.

**Expected result:** Artifact Registry repository is deleted.

---

### Step 33 — Remove IAM Bindings and Service Accounts

If your teacher allows IAM cleanup, remove the IAM bindings created for the practical and then remove the practical service accounts:

```bash
gcloud projects remove-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:$BUILD_SA" \
  --role="roles/run.admin"

gcloud projects remove-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:$BUILD_SA" \
  --role="roles/artifactregistry.writer"

gcloud projects remove-iam-policy-binding $PROJECT_ID \
  --member="serviceAccount:$BUILD_SA" \
  --role="roles/logging.logWriter"

gcloud iam service-accounts remove-iam-policy-binding $RUNTIME_SA \
  --member="serviceAccount:$BUILD_SA" \
  --role="roles/iam.serviceAccountUser"

gcloud iam service-accounts delete $BUILD_SA
gcloud iam service-accounts delete $RUNTIME_SA
```

Confirm when asked.

Removing temporary IAM bindings and deleting test service accounts keeps the project clean. In shared labs, your teacher may handle this cleanup centrally.

**Expected result:** Practical IAM bindings are removed and service accounts are deleted.

---

### Step 34 — Confirm Cleanup

Run final cleanup checks to prevent forgotten resources and unexpected charges:

```bash
gcloud run services list --region=$REGION
gcloud artifacts repositories list --location=$REGION
```

**Expected result:** The practical service and repository no longer appear.

---

## Quick Command Reference

| Purpose | Command |
|---------|---------|
| Check account/project | `gcloud auth list` <br> `gcloud config get-value project` |
| Set variables | `export PROJECT_ID=...` <br> `export REGION=us-central1` <br> `export REPOSITORY=...` <br> `export SERVICE=...` |
| Enable APIs | `gcloud services enable cloudbuild.googleapis.com run.googleapis.com artifactregistry.googleapis.com` |
| Create repo | `gcloud artifacts repositories create $REPOSITORY --repository-format=docker --location=$REGION` |
| Create runtime SA | `gcloud iam service-accounts create cloudrun-practical-runtime-sa --display-name="..."` |
| Create build SA | `gcloud iam service-accounts create cloudbuild-practical-sa --display-name="..."` |
| Grant build IAM | `gcloud projects add-iam-policy-binding $PROJECT_ID --member="serviceAccount:$BUILD_SA" --role="roles/run.admin"` <br> `gcloud projects add-iam-policy-binding $PROJECT_ID --member="serviceAccount:$BUILD_SA" --role="roles/artifactregistry.writer"` <br> `gcloud projects add-iam-policy-binding $PROJECT_ID --member="serviceAccount:$BUILD_SA" --role="roles/logging.logWriter"` <br> `gcloud iam service-accounts add-iam-policy-binding $RUNTIME_SA --member="serviceAccount:$BUILD_SA" --role="roles/iam.serviceAccountUser"` |
| Run pipeline | `gcloud builds submit --config=cloudbuild.yaml --service-account=projects/$PROJECT_ID/serviceAccounts/$BUILD_SA --substitutions=_REGION=$REGION,_REPOSITORY=$REPOSITORY,_SERVICE=$SERVICE,_RUNTIME_SA=$RUNTIME_SA` |
| Get service URL | `gcloud run services describe $SERVICE --region=$REGION --format='value(status.url)'` |
| Test app | `curl $SERVICE_URL` |
| List builds | `gcloud builds list --limit=5` |
| List services | `gcloud run services list --region=$REGION` |
| List images | `gcloud artifacts docker images list $REGION-docker.pkg.dev/$PROJECT_ID/$REPOSITORY` |
| View logs | `gcloud run services logs read $SERVICE --region=$REGION --limit=20` |
| Delete service | `gcloud run services delete $SERVICE --region=$REGION` |
| Delete repo | `gcloud artifacts repositories delete $REPOSITORY --location=$REGION` |
| Remove IAM binding | `gcloud projects remove-iam-policy-binding $PROJECT_ID --member="serviceAccount:$BUILD_SA" --role="roles/..."` |
| Delete service account | `gcloud iam service-accounts delete $BUILD_SA` <br> `gcloud iam service-accounts delete $RUNTIME_SA` |
