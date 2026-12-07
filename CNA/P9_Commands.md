# Practical 9 Commands — Use Cloud Monitoring and Logging Tools

**Lab:** Practical 9: Monitoring and Logging for Cloud Run Functions  

**Cloud Native Computing — Practical 9**  
Use Google Cloud Monitoring and Cloud Logging to observe a running cloud-native application. Deploy a small Cloud Run application, generate requests and logs, view logs in Logs Explorer, view metrics in Metrics Explorer, understand dashboards, create or review a log-based metric, understand alerting and uptime checks, and clean up resources.

> ⚠️ **Important:** Cloud Logging and Cloud Monitoring can create charges depending on log volume, custom metrics, alerting, and retention. Keep request volume small for this lab and delete test resources after completion.

---

## Phase 1 — Setup

### Step 1 — Open Google Cloud Console

Open Google Cloud Console in your browser and sign in with your assigned Google Cloud account.

- URL: `https://console.cloud.google.com`
- Use your assigned project because logs, metrics, and monitoring resources belong to a project.

**Expected result:** Google Cloud Console opens successfully.

---

### Step 2 — Select the Correct Project

Use the project selector and choose the project assigned for this practical.

Monitoring and Logging are project-based. Selecting the wrong project means you will not see the correct service logs or metrics.

**Expected result:** The correct project is selected.

---

### Step 3 — Open Cloud Shell

Open Cloud Shell from the Google Cloud Console.

Cloud Shell includes the `gcloud` CLI and allows you to deploy a small test application without installing tools locally.

**Expected result:** Cloud Shell terminal opens.

---

### Step 4 — Check Active Account and Project

Run the following commands:

```bash
gcloud auth list
gcloud config get-value project
```

Always confirm account and project before deploying or viewing observability data.

**Expected result:** Correct account and project are displayed.

---

### Step 5 — Set Environment Variables

```bash
export PROJECT_ID=$(gcloud config get-value project)
export REGION=us-central1
export SERVICE=cloudnative-observability-app
```

Variables make the later commands easier and reduce typing errors.

**Expected result:** Project, region, and service variables are set.

---

### Step 6 — Enable Required APIs

```bash
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable logging.googleapis.com
gcloud services enable monitoring.googleapis.com
```

Cloud Run, Cloud Build, Cloud Logging, and Cloud Monitoring APIs must be enabled for this lab.

**Expected result:** Required APIs are enabled or already enabled.

---

## Phase 2 — Application Code

### Step 7 — Create Application Folder

```bash
mkdir cloudnative-observability-app
cd cloudnative-observability-app
```

**Expected result:** Application folder is created and opened.

---

### Step 8 — Create package.json

```bash
cat > package.json <<'EOF'
{
  "name": "cloudnative-observability-app",
  "version": "1.0.0",
  "main": "server.js",
  "scripts": {
     "start": "node server.js"
  },
  "dependencies": {}
}
EOF
```

This defines a small Node.js application.

**Expected result:** `package.json` is created.

---

### Step 9 — Create server.js with Structured Logs

```bash
cat > server.js <<'EOF'
const http = require("http");

const port = process.env.PORT || 8080;

function log(entry) {
  console.log(JSON.stringify({
    severity: entry.severity || "INFO",
    service: "cloudnative-observability-app",
    event: entry.event,
    path: entry.path,
    message: entry.message,
    timestamp: new Date().toISOString()
  }));
}

const server = http.createServer((req, res) => {
  if (req.url === "/health") {
    log({ event: "health_check", path: req.url, message: "Health check ok" });
    res.writeHead(200, { "Content-Type": "text/plain" });
    res.end("ok");
    return;
  }

  if (req.url === "/error") {
    log({
      severity: "ERROR",
      event: "demo_error",
      path: req.url,
      message: "This is a demo error for Cloud Logging"
    });
    res.writeHead(500, { "Content-Type": "text/plain" });
    res.end("demo error\n");
    return;
  }

  log({ event: "request_success", path: req.url, message: "Request completed" });
  res.writeHead(200, { "Content-Type": "text/plain" });
  res.end("Hello from Cloud Monitoring and Logging Practical 9\n");
});

server.listen(port, () => {
  log({ event: "startup", path: "-", message: `Server listening on port ${port}` });
});
EOF
```

The application writes structured JSON logs to stdout. Cloud Run automatically sends these logs to Cloud Logging.

**Expected result:** `server.js` is created.

---

### Step 10 — Create Dockerfile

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

The Dockerfile builds a small container image and runs the app as a non-root user.

**Expected result:** `Dockerfile` is created.

---

### Step 11 — Create .dockerignore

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

`.dockerignore` keeps unnecessary and sensitive files out of the build context.

**Expected result:** `.dockerignore` is created.

---

## Phase 3 — Deploy and Generate Logs

### Step 12 — Deploy the Application to Cloud Run

```bash
gcloud run deploy $SERVICE \
  --source . \
  --region $REGION \
  --allow-unauthenticated
```

Cloud Run source deployment uses Cloud Build to build the container and deploy it. The service is public for lab testing.

**Expected result:** Cloud Run service is deployed.

---

### Step 13 — Save Service URL

```bash
export SERVICE_URL=$(gcloud run services describe $SERVICE \
  --region $REGION \
  --format='value(status.url)')

echo $SERVICE_URL
```

This URL is used to generate requests and logs.

**Expected result:** Cloud Run service URL is displayed.

---

### Step 14 — Generate Successful Requests

```bash
for i in 1 2 3 4 5; do curl $SERVICE_URL; done
```

These requests generate normal successful logs and request-count metrics.

**Expected result:** The application response appears several times.

---

### Step 15 — Generate Health Check Request

```bash
curl $SERVICE_URL/health
```

This generates a `health_check` structured log entry.

**Expected result:** The response is: `ok`

---

### Step 16 — Generate Demo Error Requests

```bash
for i in 1 2; do curl -i $SERVICE_URL/error; done
```

This intentionally generates HTTP 500 responses and ERROR logs for learning.

**Expected result:** HTTP 500 demo error responses appear.

---

## Phase 4 — Cloud Logging (Logs Explorer)

### Step 17 — Open Cloud Logging

In Google Cloud Console, search for: **Logs Explorer**

Open Logs Explorer.

Logs Explorer is where you search and filter logs from Cloud Run and other services.

**Expected result:** Logs Explorer opens.

---

### Step 18 — Filter Cloud Run Logs

Use a query similar to:

```
resource.type="cloud_run_revision"
resource.labels.service_name="cloudnative-observability-app"
```

This filter shows logs only from the Cloud Run service used in this practical.

**Expected result:** Logs from `cloudnative-observability-app` are displayed.

---

### Step 19 — Filter Error Logs

Add this condition:

```
severity>=ERROR
```

Full example:

```
resource.type="cloud_run_revision"
resource.labels.service_name="cloudnative-observability-app"
severity>=ERROR
```

Filtering by severity helps quickly find application errors.

**Expected result:** Demo error logs are displayed.

---

### Step 20 — Search Structured Log Field

Search for logs containing:

```
jsonPayload.event="demo_error"
```

Structured JSON logs make it easier to filter by fields such as `event`, `service`, or `path`.

**Expected result:** Only logs with event `demo_error` are displayed.

---

### Step 21 — View Logs Using Command Line

```bash
gcloud logging read \
  'resource.type="cloud_run_revision" AND
resource.labels.service_name="cloudnative-observability-app"' \
  --limit=10 \
  --format=json
```

Logs can be viewed from both the console and the command line.

**Expected result:** Recent log entries are displayed in JSON format.

---

## Phase 5 — Cloud Monitoring

### Step 22 — Open Cloud Monitoring

In Google Cloud Console, search for: **Monitoring**

Open Cloud Monitoring.

Cloud Monitoring shows metrics, dashboards, alerts, incidents, and uptime checks.

**Expected result:** Cloud Monitoring opens.

---

### Step 23 — Open Metrics Explorer

In Cloud Monitoring, open: **Metrics Explorer**

Metrics Explorer lets you select a resource and metric to create charts.

**Expected result:** Metrics Explorer opens.

---

### Step 24 — View Request Count Metric

In Metrics Explorer:

- **Resource type:** Cloud Run Revision or Cloud Run Service
- **Metric:** Request count
- **Filter:** Service name = `cloudnative-observability-app`

Request count shows how many requests your Cloud Run service received.

**Expected result:** A request count chart appears.

---

### Step 25 — View Request Latency Metric

In Metrics Explorer, choose a Cloud Run latency metric such as:

**Request latencies**

Filter by the service name.

Latency shows how long requests take. In real systems, p95 or p99 latency is often more useful than average latency.

**Expected result:** A latency chart appears.

---

### Step 26 — View Error-Related Metrics

Use request count grouped or filtered by response code class, such as `5xx`.

Error-rate monitoring helps detect when users are receiving failures.

**Expected result:** You can identify request counts by response code class.

---

### Step 27 — Create or Review a Dashboard

If you have permission, create a custom dashboard named:

**cloudnative-practical-9-dashboard**

Add charts for:
- Request count
- Request latency
- Container instance count
- Error count or 5xx responses

Dashboards collect important metrics in one place for easier observation.

**Expected result:** A dashboard is created or the dashboard concept is reviewed.

---

### Step 28 — Create or Review a Log-Based Metric

In Logs Explorer, use the filter:

```
resource.type="cloud_run_revision"
resource.labels.service_name="cloudnative-observability-app"
jsonPayload.event="demo_error"
```

If you have permission, create a counter metric named:

**cloudnative_demo_error_count**

A log-based metric counts specific log entries and makes them available in Cloud Monitoring.

**Expected result:** Log-based metric is created or its creation process is reviewed.

---

### Step 29 — Understand Log-Based Alerting

In Logs Explorer, review the option to create an alert from a log query.

Example alert idea:

Trigger when `jsonPayload.event="demo_error"` appears.

Log-based alerts are useful when you need to be notified about a specific event appearing in logs.

**Expected result:** You can see how a log query can become an alert.

---

### Step 30 — Understand Metric-Based Alerting

In Cloud Monitoring, open **Alerting** and review **Create Policy**.

Example alert idea:

Trigger when 5xx errors are greater than a threshold for several minutes.

Metric-based alerts are useful for trends, rates, and threshold-based problems. Avoid noisy thresholds that alert too often.

**Expected result:** You can see the metric-based alerting workflow.

---

### Step 31 — Understand Uptime Checks

In Cloud Monitoring, open **Uptime checks**.

Review how to create an uptime check for the Cloud Run service URL.

Uptime checks test whether a public service endpoint is reachable from outside.

**Expected result:** You can see the purpose of uptime checks.

---

### Step 32 — Review Cloud Run Service Metrics Page

Open Cloud Run, select:

**cloudnative-observability-app**

Open the **Metrics** tab.

Cloud Run provides service-specific metrics directly on the service page, while Cloud Monitoring gives more advanced charting and filtering options.

**Expected result:** Cloud Run metrics are visible.

---

### Step 33 — Review Cloud Run Logs Page

On the Cloud Run service page, open **Logs**.

Cloud Run service logs are also accessible directly from the service page for quick troubleshooting.

**Expected result:** Cloud Run logs are visible.

---

## Phase 6 — Clean Up

### Step 34 — Delete Optional Alerting Resources

If you created test alert policies, uptime checks, log-based metrics, or dashboards, delete them if your teacher instructs cleanup.

Monitoring resources should be cleaned up after lab use to avoid clutter and unnecessary notifications.

**Expected result:** Optional monitoring resources are deleted or reviewed for teacher cleanup.

---

### Step 35 — Delete Cloud Run Service

```bash
gcloud run services delete $SERVICE \
  --region $REGION
```

Confirm when asked.

Deleting the test service stops new logs and metrics from being generated.

**Expected result:** Cloud Run service is deleted.

---

### Step 36 — Optional Cleanup of Source Deployment Images

If your teacher instructs you to clean up images, open Artifact Registry and delete only images created for this practical.

Cloud Run source deployments can create container images. Delete only lab images, not shared images.

**Expected result:** Practical-related images are reviewed or deleted.

---

### Step 37 — Confirm Service Cleanup

```bash
gcloud run services list --region $REGION
```

Final cleanup checks help avoid forgotten cloud resources.

**Expected result:** `cloudnative-observability-app` no longer appears.

---

## Quick Command Reference

| Purpose | Command |
|---------|---------|
| Check account/project | `gcloud auth list` <br> `gcloud config get-value project` |
| Set variables | `export PROJECT_ID=...` <br> `export REGION=us-central1` <br> `export SERVICE=cloudnative-observability-app` |
| Enable APIs | `gcloud services enable run.googleapis.com cloudbuild.googleapis.com logging.googleapis.com monitoring.googleapis.com` |
| Deploy to Cloud Run | `gcloud run deploy $SERVICE --source . --region $REGION --allow-unauthenticated` |
| Get service URL | `gcloud run services describe $SERVICE --region $REGION --format='value(status.url)'` |
| Generate requests | `for i in 1 2 3 4 5; do curl $SERVICE_URL; done` |
| Generate health check | `curl $SERVICE_URL/health` |
| Generate errors | `for i in 1 2; do curl -i $SERVICE_URL/error; done` |
| Read logs (CLI) | `gcloud logging read 'resource.type="cloud_run_revision" AND resource.labels.service_name="cloudnative-observability-app"' --limit=10 --format=json` |
| List services | `gcloud run services list --region $REGION` |
| Delete service | `gcloud run services delete $SERVICE --region $REGION` |
| View logs (Console) | Open Logs Explorer in Google Cloud Console |
| View metrics (Console) | Open Metrics Explorer in Cloud Monitoring |
