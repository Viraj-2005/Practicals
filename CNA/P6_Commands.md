# Practical 6 Commands — GKE Cluster and Deploy Applications

**Lab:** Practical 6: Deploying GKE Autopilot Clusters from Cloud Shell  

**Cloud Native Computing — Practical 6**  
Create a Google Kubernetes Engine (GKE) Autopilot cluster and deploy applications using Pods and Services.

> ⚠️ **Important:** GKE clusters, running Pods, external LoadBalancers, and public IP addresses can create cloud charges. Always delete lab resources after the practical unless your teacher instructs you to keep them.

---

## Part 1: Setup

### Step 1 — Open Google Cloud Console

Open Google Cloud Console in your browser and sign in with your assigned Google Cloud account.

- URL: `https://console.cloud.google.com`
- Use your assigned lab account and project.

**Expected result:** Google Cloud Console opens successfully.

---

### Step 2 — Select the Correct Project

Use the project selector in Google Cloud Console and choose the project assigned for this practical.

GKE clusters are created inside a project. Selecting the wrong project can cause permission, billing, and cleanup problems.

**Expected result:** The correct project is selected.

---

### Step 3 — Open Cloud Shell

Click the Cloud Shell icon in Google Cloud Console.

Cloud Shell already includes `gcloud` and `kubectl`, so you do not need to install Kubernetes tools on lab PCs.

**Expected result:** Cloud Shell terminal opens.

---

### Step 4 — Check Active Account and Project

Run the following commands to confirm which account and project will be used by `gcloud` and `kubectl`:

```bash
gcloud auth list
gcloud config get-value project
```

**Expected result:** The correct account and project are displayed.

---

### Step 5 — Enable Required APIs (if needed)

Enable the Kubernetes Engine API before creating a GKE cluster:

```bash
gcloud services enable container.googleapis.com
```

**Expected result:** The Kubernetes Engine API is enabled or already enabled.

---

### Step 6 — Set Default Region

Choose the region instructed by your teacher. Using the same region for the whole class makes troubleshooting easier.

Example:

```bash
gcloud config set compute/region us-central1
```

> **Note:** If you receive a location constraint error, use a region allowed by your project instead.

**Expected result:** Default compute region is set.

---

### Step 7 — Create a GKE Autopilot Cluster

Create a GKE Autopilot cluster. Autopilot lets Google manage the nodes, scaling, and many security defaults.

```bash
gcloud container clusters create-auto cloudnative-cluster-1 --location=us-central1
```

Replace `us-central1` with your assigned region if required.

**Expected result:** The cluster creation starts. It may take several minutes.

---

### Step 8 — Verify Cluster Creation

List clusters to confirm yours appears:

```bash
gcloud container clusters list
```

**Expected result:** `cloudnative-cluster-1` appears in the cluster list.

---

### Step 9 — Connect kubectl to the Cluster

Configure `kubectl` to communicate with your cluster:

```bash
gcloud container clusters get-credentials cloudnative-cluster-1 --location=us-central1
```

**Expected result:** `kubectl` context is configured for the cluster.

---

## Part 2: Deploy Your App

### Step 10 — Check Cluster Nodes

View cluster node information:

```bash
kubectl get nodes
```

In Autopilot, Google manages nodes for you. You may still see node information, but you do not manually manage node pools like in Standard mode.

**Expected result:** Cluster node information is displayed.

---

### Step 11 — Check Current Kubernetes Resources

View current Pods, Deployments, and Services in the default namespace:

```bash
kubectl get pods
kubectl get deployments
kubectl get services
```

**Expected result:** No application resources may exist yet, except the default Kubernetes Service.

---

### Step 12 — Create a Deployment

Create a Deployment named `hello-server`. The Deployment creates a Pod that runs the sample `hello-app` container image.

```bash
kubectl create deployment hello-server \
  --image=us-docker.pkg.dev/google-samples/containers/gke/hello-app:1.0
```

**Expected result:** Deployment `hello-server` is created.

---

### Step 13 — View the Deployment

```bash
kubectl get deployments
```

**Expected result:** `hello-server` appears in the Deployment list.

---

### Step 14 — View the Pods

The Pod is created by the Deployment. Its name usually includes the Deployment name plus generated characters.

```bash
kubectl get pods
```

**Expected result:** A Pod for `hello-server` appears and reaches Running status.

---

### Step 15 — Describe the Pod

Copy the Pod name from `kubectl get pods` and replace `POD_NAME` below:

```bash
kubectl describe pod POD_NAME
```

The describe command shows detailed information such as container image, events, resource requests, status, and scheduling details.

**Expected result:** Detailed Pod information is displayed.

---

### Step 16 — View Application Logs

Logs help you understand what the application is doing inside the container.

```bash
kubectl logs deployment/hello-server
```

**Expected result:** Application logs are displayed if the container has written logs.

---

### Step 17 — Expose the Deployment Using a ClusterIP Service

Create a Service that forwards traffic from Service port 80 to container port 8080. ClusterIP keeps access internal to the cluster.

```bash
kubectl expose deployment hello-server \
  --type=ClusterIP \
  --port=80 \
  --target-port=8080
```

**Expected result:** Service `hello-server` is created.

---

### Step 18 — View Services

```bash
kubectl get services
```

**Expected result:** `hello-server` appears as a ClusterIP Service.

---

### Step 19 — Test the Application Using Port-Forward

Forward traffic from your terminal to the Service inside the cluster. Port-forward lets you test the application without creating a public LoadBalancer.

```bash
kubectl port-forward service/hello-server 8080:80
```

Then open Cloud Shell web preview on port 8080, or in another Cloud Shell tab run:

```bash
curl http://localhost:8080
```

**Expected result:** The hello-app response is displayed.

---

### Step 20 — Stop Port-Forward

Port-forward runs in the foreground until you stop it.

Press:

```
Ctrl + C
```

**Expected result:** Port-forwarding stops.

---

### Step 21 — Scale the Deployment

Scaling increases the number of Pods managed by the Deployment.

```bash
kubectl scale deployment hello-server --replicas=3
```

**Expected result:** The Deployment is updated to three replicas.

---

### Step 22 — View Scaled Pods

```bash
kubectl get pods
```

You should now see three Pods for the same application.

**Expected result:** Three `hello-server` Pods appear or are being created.

---

### Step 23 — Understand Self-Healing

Delete one Pod manually:

```bash
kubectl delete pod POD_NAME
```

Then run:

```bash
kubectl get pods
```

The Deployment controller notices that one Pod is missing and creates a new Pod to maintain the desired replica count.

**Expected result:** A replacement Pod is created automatically.

---

### Step 24 — View ReplicaSet

A ReplicaSet is created by the Deployment and is responsible for maintaining the desired number of Pods.

```bash
kubectl get replicasets
```

**Expected result:** A ReplicaSet for `hello-server` is displayed.

---

### Step 25 — Delete the Service

Deleting the Service removes the stable network endpoint.

```bash
kubectl delete service hello-server
```

**Expected result:** Service `hello-server` is deleted.

---

### Step 26 — Delete the Deployment

Deleting the Deployment removes the managed Pods and ReplicaSet.

```bash
kubectl delete deployment hello-server
```

**Expected result:** Deployment and Pods are deleted.

---

### Step 27 — Confirm Application Cleanup

Always confirm that application resources are deleted before deleting or leaving the cluster.

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

**Expected result:** `hello-server` Deployment, Pods, and Service no longer appear.

---

### Step 28 — Delete the GKE Cluster

Deleting the cluster is important to avoid ongoing GKE-related charges after the practical.

```bash
gcloud container clusters delete cloudnative-cluster-1 --location=us-central1
```

Confirm when asked.

**Expected result:** The cluster deletion starts and completes after some time.

---

### Step 29 — Confirm Cluster Deletion

This final check confirms that the lab cluster is no longer running.

```bash
gcloud container clusters list
```

**Expected result:** `cloudnative-cluster-1` is not listed.

---

## Quick Command Reference

| Purpose | Command |
|---------|---------|
| Check account/project | `gcloud auth list` <br> `gcloud config get-value project` |
| Enable API | `gcloud services enable container.googleapis.com` |
| Set region | `gcloud config set compute/region <region>` |
| Create cluster | `gcloud container clusters create-auto <name> --location=<region>` |
| List clusters | `gcloud container clusters list` |
| Connect kubectl | `gcloud container clusters get-credentials <name> --location=<region>` |
| Get nodes | `kubectl get nodes` |
| Create deployment | `kubectl create deployment <name> --image=` |
| Get deployments | `kubectl get deployments` |
| Get pods | `kubectl get pods` |
| Describe pod | `kubectl describe pod <pod-name>` |
| View logs | `kubectl logs deployment/<name>` |
| Expose service | `kubectl expose deployment <name> --type=ClusterIP --port=80 --target-port=8080` |
| Get services | `kubectl get services` |
| Port-forward | `kubectl port-forward service/<name> 8080:80` |
| Scale deployment | `kubectl scale deployment <name> --replicas=3` |
| Delete pod | `kubectl delete pod <pod-name>` |
| Get replicasets | `kubectl get replicasets` |
| Delete service | `kubectl delete service <name>` |
| Delete deployment | `kubectl delete deployment <name>` |
| Delete cluster | `gcloud container clusters delete <name> --location=<region>` |
