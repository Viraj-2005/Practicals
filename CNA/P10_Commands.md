# Practical 10 Commands — Develop and Deploy Serverless Functions

**Lab:** Practical 10: Build Serverless Applications with Cloud Run Functions  

**Cloud Native Computing — Practical 10**  
Develop, deploy, test, observe, and clean up a serverless HTTP function using Google Cloud Run functions. Write a small Node.js function, deploy it from source code, test it with HTTP requests, view logs, understand authentication options, and review current serverless function best practices.

> ⚠️ **Important:** Serverless functions can create charges based on invocations, compute time, networking, logs, and stored build artifacts. Keep test requests small and delete lab resources after the practical.

---

## Phase 1 — Setup

### Step 1 — Open Google Cloud Console

Open Google Cloud Console in your browser and sign in with your assigned Google Cloud account.

- URL: `https://console.cloud.google.com`
- Use the assigned lab account and project because serverless resources belong to a specific project.

**Expected result:** Google Cloud Console opens successfully.

---

### Step 2 — Select the Correct Project

Use the project selector and choose the project assigned for this practical.

Selecting the wrong project can create deployment, billing, and cleanup problems.

**Expected result:** The correct project is selected.

---

### Step 3 — Open Cloud Shell

Open Cloud Shell from the Google Cloud Console.

Cloud Shell includes `gcloud` and avoids local installation on lab PCs.

**Expected result:** Cloud Shell opens.

---

### Step 4 — Check Active Account and Project

Run the following commands:

```bash
gcloud auth list
gcloud config get-value project
```

These commands confirm the identity and project used for deployment.

**Expected result:** Correct account and project are displayed.

---

### Step 5 — Set Environment Variables

```bash
export PROJECT_ID=$(gcloud config get-value project)
export REGION=us-central1
export FUNCTION_NAME=cloudnative-http-function
```

Variables make commands shorter and reduce typing mistakes.

**Expected result:** Project, region, and function name variables are set.

---

### Step 6 — Enable Required APIs

```bash
gcloud services enable run.googleapis.com
gcloud services enable cloudbuild.googleapis.com
gcloud services enable artifactregistry.googleapis.com
gcloud services enable logging.googleapis.com
```

Cloud Run functions use Cloud Run infrastructure and build services, so these APIs must be enabled.

**Expected result:** Required APIs are enabled or already enabled.

---

## Phase 2 — Function Code

### Step 7 — Create Function Folder

```bash
mkdir cloudnative-serverless-function
cd cloudnative-serverless-function
```

**Expected result:** Function folder is created and opened.

---

### Step 8 — Create package.json

```bash
cat > package.json <<'EOF'
{
  "name": "cloudnative-serverless-function",
  "version": "1.0.0",
  "private": true,
  "main": "index.js",
  "scripts": {
     "start": "functions-framework --target=helloHttp"
  },
  "dependencies": {
     "@google-cloud/functions-framework": "latest"
  }
}
EOF
```

`package.json` declares the Functions Framework dependency and the function target. For production, teams usually pin dependency versions through a lock file after testing.

**Expected result:** `package.json` is created.

---

### Step 9 — Create index.js

```bash
cat > index.js <<'EOF'
const functions = require("@google-cloud/functions-framework");

functions.http("helloHttp", (req, res) => {
  const name = req.query.name || "Cloud Native Student";

  console.log(JSON.stringify({
    severity: "INFO",
    event: "function_invoked",
    function: "helloHttp",
    name: name,
    message: "HTTP function invoked successfully",
    timestamp: new Date().toISOString()
  }));

  res.status(200).send(`Hello ${name}! This response is from a serverless Cloud Run function.\n`);
});
EOF
```

This code registers an HTTP function named `helloHttp`. It reads a `name` from the query string, writes a structured log, and always sends an HTTP response.

**Expected result:** `index.js` is created.

---

### Step 10 — Review the Function Code

```bash
cat index.js
```

Before deploying, always review code to confirm the function entry point and response logic.

**Expected result:** Function code is displayed.

---

## Phase 3 — Deploy and Test

### Step 11 — Deploy the HTTP Function

```bash
gcloud run deploy $FUNCTION_NAME \
  --source . \
  --function helloHttp \
  --base-image nodejs24 \
  --region $REGION \
  --allow-unauthenticated
```

This deploys source code as a Cloud Run function. Public access is allowed only for simple lab testing.

**Expected result:** The function is built and deployed.

---

### Step 12 — Save Function URL

```bash
export FUNCTION_URL=$(gcloud run services describe $FUNCTION_NAME \
  --region $REGION \
  --format='value(status.url)')

echo $FUNCTION_URL
```

Cloud Run functions are accessible through a Cloud Run service URL.

**Expected result:** Function URL is displayed.

---

### Step 13 — Test the Function

```bash
curl $FUNCTION_URL
```

This sends a basic HTTP request to the function.

**Expected result:** The function returns a greeting message.

---

### Step 14 — Test with Query Parameter

```bash
curl "$FUNCTION_URL?name=Student"
```

Query parameters allow clients to send simple input to HTTP functions.

**Expected result:** The function returns:

```
Hello Student! This response is from a serverless Cloud Run function.
```

---

### Step 15 — Test from Browser

Open the function URL in a browser.

Example:

```
https://FUNCTION_URL?name=Cloud
```

HTTP functions can be called from browsers, API clients, or other services.

**Expected result:** The browser displays the function response.

---

## Phase 4 — Observe Logs and Metrics

### Step 16 — View Function Logs

```bash
gcloud run services logs read $FUNCTION_NAME \
  --region $REGION \
  --limit=20
```

Logs help verify that the function ran and help troubleshoot errors.

**Expected result:** Recent function logs are displayed.

---

### Step 17 — Open Logs Explorer

In Google Cloud Console, search for: **Logs Explorer**

Use a filter similar to:

```
resource.type="cloud_run_revision"
resource.labels.service_name="cloudnative-http-function"
```

Cloud Run functions write logs to Cloud Logging because they run on Cloud Run infrastructure.

**Expected result:** Logs for the function are visible.

---

### Step 18 — Filter Structured Log Event

In Logs Explorer, search for:

```
jsonPayload.event="function_invoked"
```

Structured logs make it easier to filter important function events.

**Expected result:** Function invocation logs are filtered.

---

### Step 19 — View Function in Cloud Run

Open Cloud Run in the console and select:

**cloudnative-http-function**

Cloud Run functions appear as Cloud Run services, so you can view revisions, logs, metrics, and configuration.

**Expected result:** Function service details are visible.

---

### Step 20 — Review Metrics

Open the **Metrics** tab for the function service.

Observe:
- Request count
- Request latency
- Instance count
- Error count if any

Serverless functions automatically emit Cloud Run metrics.

**Expected result:** Metrics are visible for the function.

---

## Phase 5 — Security Concepts

### Step 21 — Understand Authenticated Function Option

For production, a function can be deployed without public access by using:

```bash
--no-allow-unauthenticated
```

Authenticated functions require IAM permission to invoke. This is safer than public access for internal APIs or sensitive operations.

**Expected result:** You can see the difference between public and authenticated functions.

---

### Step 22 — Understand Service Account Option

For production, deploy functions with a dedicated service account:

```bash
--service-account SERVICE_ACCOUNT_EMAIL
```

Dedicated service accounts follow least privilege. Avoid using broad default service accounts for production functions.

**Expected result:** You can see that functions have runtime identities.

---

### Step 23 — Understand Secrets Option

If the function needs sensitive values, use Secret Manager instead of source code or plain environment variables.

Never hard-code passwords, API keys, or tokens in function source code.

**Expected result:** You can see the purpose of Secret Manager.

---

### Step 24 — Optional Local Framework Concept

The Functions Framework can also run functions locally if Node.js is installed:

```bash
npm install
npm start
```

Local testing is useful for developers, but in this lab Cloud Shell deployment is enough.

**Expected result:** You can see that Functions Framework supports local testing.

---

### Step 25 — Optional Event-Driven Function Concept

Event-driven functions can be triggered by services such as:
- Pub/Sub
- Cloud Storage
- Firestore
- Eventarc events

HTTP functions respond to requests. Event-driven functions respond to cloud events.

**Expected result:** You can see the difference between HTTP and event-driven functions.

---

## Phase 6 — Clean Up

### Step 26 — Delete the Function

```bash
gcloud run services delete $FUNCTION_NAME \
  --region $REGION
```

Confirm when asked.

Deleting the function stops the endpoint and prevents further invocations.

**Expected result:** The function service is deleted.

---

### Step 27 — Optional Cleanup of Build Artifacts

Cloud Run function deployment can create build artifacts in Artifact Registry. If your teacher instructs cleanup, open Artifact Registry and delete only images created for this practical.

Be careful not to delete shared images or repositories used by other lab groups or services.

**Expected result:** Practical-related images are reviewed or deleted if required.

---

### Step 28 — Confirm Cleanup

```bash
gcloud run services list --region $REGION
```

Always verify that lab services are removed after cloud practicals.

**Expected result:** `cloudnative-http-function` no longer appears.

---

## Optional Secure Deployment Version

If your teacher wants you to practice authenticated functions, deploy without public access:

```bash
gcloud run deploy $FUNCTION_NAME \
  --source . \
  --function helloHttp \
  --base-image nodejs24 \
  --region $REGION \
  --no-allow-unauthenticated
```

Then grant Cloud Run Invoker only to a specific user or service account.

This is safer for real applications because only authorized identities can invoke the function.

---

## Quick Command Reference

| Purpose | Command |
|---------|---------|
| Check account/project | `gcloud auth list` <br> `gcloud config get-value project` |
| Set variables | `export PROJECT_ID=...` <br> `export REGION=us-central1` <br> `export FUNCTION_NAME=cloudnative-http-function` |
| Enable APIs | `gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com logging.googleapis.com` |
| Deploy function | `gcloud run deploy $FUNCTION_NAME --source . --function helloHttp --base-image nodejs24 --region $REGION --allow-unauthenticated` |
| Get function URL | `gcloud run services describe $FUNCTION_NAME --region $REGION --format='value(status.url)'` |
| Test function | `curl $FUNCTION_URL` |
| Test with query param | `curl "$FUNCTION_URL?name=Student"` |
| View logs (CLI) | `gcloud run services logs read $FUNCTION_NAME --region $REGION --limit=20` |
| View logs (Console) | Open Logs Explorer in Google Cloud Console |
| List services | `gcloud run services list --region $REGION` |
| Delete function | `gcloud run services delete $FUNCTION_NAME --region $REGION` |
| Deploy authenticated | `gcloud run deploy $FUNCTION_NAME --source . --function helloHttp --base-image nodejs24 --region $REGION --no-allow-unauthenticated` |
