# Practical 1 Commands — Create Cloud Account and Explore Console

**Lab:** Practical 1: Create The Cloud Account And Explore Cloud Console And Basic Services  

**Cloud Native Architecture — Practical 1**  
Create or access a cloud account, understand the cloud console interface, identify basic cloud services, and learn safe first steps before creating chargeable resources.

---

## Step-by-Step Commands

### Step 1 — Open Google Cloud website

Open a web browser and go to:

```
https://cloud.google.com
```

**Expected result:** The Google Cloud home page opens.

---

### Step 2 — Open Google Cloud Console

Click Console or open:

```
https://console.cloud.google.com
```

**Expected result:** The Google Cloud Console sign-in page or dashboard appears.

---

### Step 3 — Sign in with a Google account

Sign in using your Google account or institution-provided account.

**Expected result:** You are signed in to Google Cloud Console.

---

### Step 4 — Accept terms if asked

Read and accept terms of service if prompted.

**Expected result:** You can continue to the console.

---

### Step 5 — Check the top navigation bar

Identify search bar, project selector, notifications, Cloud Shell, help, and profile icons.

**Expected result:** You can identify the main navigation controls.

---

### Step 6 — Locate the project selector

Find and click the project selector near the top of the console.

**Expected result:** A project selection window opens.

---

### Step 7 — View existing projects

Check whether any projects already exist in the project selector.

**Expected result:** You can see a list of available projects or an option to create a project.

Open: `https://console.cloud.google.com/cloud-resource-manager`

---

### Step 8 — Create a project only if required

Click **New Project**, enter name `cloud-native-practical`, click **Create**.

**Expected result:** A new project is created and selected.

Open: `https://console.cloud.google.com/projectcreate`

---

### Step 9 — Confirm the selected project

Verify the project name shown at the top of the console.

**Expected result:** The correct project name is visible in the top navigation bar.

---

### Step 10 — Open the navigation menu

Click the hamburger menu icon in the top-left corner.

**Expected result:** The main Google Cloud navigation menu opens.

---

### Step 11 — Explore Compute Engine

Search for Compute Engine and open it; do **not** create a VM.

**Expected result:** You can view the Compute Engine section. Observation: Compute Engine is used for creating VM instances.

Open: `https://console.cloud.google.com/compute/instances`

---

### Step 12 — Explore Cloud Storage

Search for Cloud Storage and open it; do **not** create a bucket.

**Expected result:** You can view the Cloud Storage section. Observation: Cloud Storage is used for object storage.

Open: `https://console.cloud.google.com/storage/browser`

---

### Step 13 — Explore IAM

Search for IAM and open IAM and Admin.

**Expected result:** You can view IAM and permission-related options. Observation: IAM is used to manage users, roles, and permissions.

Open: `https://console.cloud.google.com/iam-admin/iam`

---

### Step 14 — Explore Cloud Run

Search for and open Cloud Run.

**Expected result:** You can view the Cloud Run page. Observation: Cloud Run can run containerized applications in a managed serverless environment.

Open: `https://console.cloud.google.com/run`

---

### Step 15 — Explore Kubernetes Engine

Search for Kubernetes Engine and open it; do **not** create a cluster.

**Expected result:** You can view the Kubernetes Engine section. Observation: GKE is used to create and manage Kubernetes clusters.

Open: `https://console.cloud.google.com/kubernetes/list`

---

### Step 16 — Explore Cloud Functions

Search for and open Cloud Functions.

**Expected result:** You can view the Cloud Functions section. Observation: Cloud Functions is used for event-driven serverless functions.

Open: `https://console.cloud.google.com/functions/list`

---

### Step 17 — Explore Cloud Monitoring

Search for and open Cloud Monitoring.

**Expected result:** You can view monitoring dashboards or monitoring setup options. Observation: Cloud Monitoring is used to observe resource health and performance metrics.

Open: `https://console.cloud.google.com/monitoring`

---

### Step 18 — Explore Cloud Logging

Search for and open Cloud Logging.

**Expected result:** You can view the logging section. Observation: Cloud Logging is used to view and analyze logs.

Open: `https://console.cloud.google.com/logs/query`

---

### Step 19 — Open Cloud Shell

Click the Cloud Shell icon and wait for it to start.

**Expected result:** A terminal opens at the bottom or in a new window.

---

### Step 20 — Run a basic Cloud Shell command

In Cloud Shell run:

```bash
gcloud --version
```

**Expected result:** Version information for Google Cloud CLI appears.

---

### Step 21 — Check active account in Cloud Shell

Run:

```bash
gcloud auth list
```

**Expected result:** Your signed-in account appears in the output.

---

### Step 22 — Check active project in Cloud Shell

Run:

```bash
gcloud config get-value project
```

**Expected result:** The selected project ID appears.

---

### Step 23 — Review billing section carefully

Search for Billing and open it; do **not** add payment details unless instructed.

**Expected result:** You can identify whether billing is enabled, disabled, or managed by your organization.

Open: `https://console.cloud.google.com/billing`

---

### Step 24 — Review quotas section

Search for Quotas and open the quotas page.

**Expected result:** You can view quota-related information for cloud services.

Open: `https://console.cloud.google.com/iam-admin/quotas`

---

### Step 25 — Do not create unnecessary resources

Verify no VM instances, clusters, buckets, Cloud Run services, functions, or databases were created.

**Expected result:** No unnecessary paid resources are running.

---

## Quick Command Reference

| Purpose | Command |
|---------|---------|
| Check gcloud version | `gcloud --version` |
| Check active account | `gcloud auth list` |
| Check active project | `gcloud config get-value project` |

---

## Safety Note

Do not create unnecessary chargeable resources (VMs, clusters, buckets, Cloud Run services, functions, databases) during this practical. Verify no unintended resources were created in the console.
