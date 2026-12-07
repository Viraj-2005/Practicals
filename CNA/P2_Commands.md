# Practical 2 Commands — Create and Configure VM Instances

**Lab:** Practical 2: Create And Configure Vm Instances On Google Cloud Platform  

**Cloud Native Architecture — Practical 2**  
Create, configure, connect to, inspect, stop, start, and delete a virtual machine instance on Google Cloud Platform using Compute Engine.

---

## Step-by-Step Commands

### Step 1 — Open Google Cloud Console

Open `https://console.cloud.google.com` and sign in.

**Expected result:** Google Cloud Console opens successfully.

---

### Step 2 — Select the correct project

Use the project selector to choose the practical project.

**Expected result:** The correct project name is visible in the top navigation bar.

---

### Step 3 — Open Compute Engine

Search for Compute Engine and open it.

**Expected result:** The Compute Engine page opens.

Open: `https://console.cloud.google.com/compute`

---

### Step 4 — Enable Compute Engine API if asked

Click **Enable** and wait for initialization.

**Expected result:** Compute Engine becomes available for the project.

---

### Step 5 — Open VM instances page

In Compute Engine click **VM instances**.

**Expected result:** The VM instances list page opens.

Open: `https://console.cloud.google.com/compute/instances`

---

### Step 6 — Click Create Instance

Click **Create Instance** to start the VM creation form.

**Expected result:** The Create an instance page opens.

---

### Step 7 — Enter VM name

Enter VM name: `cloudnative-vm-1`

**Expected result:** The VM name is entered.

---

### Step 8 — Select region and zone

Choose region `us-central1` and zone `us-central1-a` as instructed.

**Expected result:** Region and zone are selected.

---

### Step 9 — Select machine type

Choose E2 series, `e2-micro` or `e2-small`.

**Expected result:** A suitable small machine type is selected.

---

### Step 10 — Configure boot disk

Choose Debian Linux, balanced persistent disk, 10 GB.

**Expected result:** Boot disk is configured.

---

### Step 11 — Review identity and API access

Review service account settings; keep default or least-privilege.

**Expected result:** Service account setting is reviewed.

---

### Step 12 — Add labels

Add labels `purpose=practical` and `owner=student`.

**Expected result:** Labels are added to the VM configuration.

---

### Step 13 — Review firewall options

Leave HTTP/HTTPS unchecked unless web server test required.

**Expected result:** Firewall options are reviewed.

---

### Step 14 — Review advanced security options

Keep Shielded VM protections enabled.

**Expected result:** Security options are reviewed.

---

### Step 15 — Create the VM

Review settings and click **Create**.

**Expected result:** The VM appears in the VM instances list.

---

### Step 16 — Wait until VM is running

Wait until VM status becomes **Running**.

**Expected result:** The VM is running.

---

### Step 17 — Observe VM details

Observe name, zone, internal IP, external IP, and status.

**Expected result:** Basic VM details are identified.

---

### Step 18 — Connect to the VM using SSH

Click the **SSH** button next to the VM.

**Expected result:** An SSH terminal opens.

---

### Step 19 — Run hostname command

Inside SSH run:

```bash
hostname
```

**Expected result:** The VM hostname appears.

---

### Step 20 — Check operating system information

Run:

```bash
cat /etc/os-release
```

**Expected result:** Operating system details are displayed.

---

### Step 21 — Check disk usage

Run:

```bash
df -h
```

**Expected result:** Disk usage information appears.

---

### Step 22 — Check memory usage

Run:

```bash
free -h
```

**Expected result:** Memory usage information appears.

---

### Step 23 — Check CPU information

Run:

```bash
lscpu
```

**Expected result:** CPU information appears.

---

### Step 24 — Update package information

Run:

```bash
sudo apt update
```

**Expected result:** Package information is updated.

---

### Step 25 — Optional web server test

If instructed:

```bash
sudo apt install -y nginx; systemctl status nginx
```

**Expected result:** Nginx is installed and running if this optional step is performed.

---

### Step 26 — Exit SSH session

Run:

```bash
exit
```

**Expected result:** SSH session is closed.

---

### Step 27 — Stop the VM

Select the VM and click **Stop**; confirm if asked.

**Expected result:** VM status changes to stopped or terminated.

---

### Step 28 — Start the VM again

Select stopped VM and click **Start/Resume**.

**Expected result:** VM returns to running status.

---

### Step 29 — Delete the VM after practical

Select the VM and click **Delete**; confirm deletion.

**Expected result:** The VM is deleted from the VM instances list.

---

### Step 30 — Check that no test VM remains

Refresh VM instances page and confirm test VM is gone.

**Expected result:** No unnecessary VM instance remains.

---

## Quick Command Reference

| Purpose | Command |
|---------|---------|
| Hostname | `hostname` |
| OS info | `cat /etc/os-release` |
| Disk usage | `df -h` |
| Memory usage | `free -h` |
| CPU info | `lscpu` |
| Update packages | `sudo apt update` |
| Install nginx | `sudo apt install -y nginx; systemctl status nginx` |
| Exit SSH | `exit` |

---

## Safety Note

Always delete the VM after the practical to avoid ongoing Compute Engine charges. Confirm no test VM remains in the instances list.
