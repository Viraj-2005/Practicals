# Practical 3 Commands — Create Buckets In Cloud Storage

**Lab:** Practical 3: Create Buckets In Cloud Storage  

**Cloud Native Architecture — Practical 3**  
Create, configure, upload to, inspect, and delete a Google Cloud Storage bucket using safe beginner-friendly settings.

---

## Step-by-Step Commands

### Step 1 — Open Google Cloud Console

Open `https://console.cloud.google.com` and sign in.

**Expected result:** Google Cloud Console opens successfully.

Open: `https://console.cloud.google.com/storage/browser`

---

### Step 2 — Select the correct project

Use project selector to select the practical project.

**Expected result:** The correct project is selected.

---

### Step 3 — Open Cloud Storage

Search for Cloud Storage and open it.

**Expected result:** The Cloud Storage page opens.

---

### Step 4 — Open Buckets page

In Cloud Storage open **Buckets**.

**Expected result:** The buckets list page opens.

---

### Step 5 — Click Create

Click **Create** or **Create bucket**.

**Expected result:** The bucket creation page opens.

---

### Step 6 — Enter a globally unique bucket name

Enter name like `cloudnative-practical-3-yourname-2026`

**Expected result:** A valid unique bucket name is entered.

---

### Step 7 — Choose bucket location type

Choose **Region** and select `us-central1` or instructed region.

**Expected result:** Bucket location is selected.

---

### Step 8 — Choose default storage class

Select **Standard** storage class.

**Expected result:** Standard storage class is selected.

---

### Step 9 — Configure access control

Choose **Uniform bucket-level access**.

**Expected result:** Uniform bucket-level access is selected or enabled.

---

### Step 10 — Configure public access prevention

Choose **Enforce public access prevention**.

**Expected result:** Public access prevention is enforced or inherited.

---

### Step 11 — Review object protection settings

Keep default soft delete protection or configure as instructed.

**Expected result:** Object protection settings are reviewed.

---

### Step 12 — Add labels

Add labels `purpose=practical` and `owner=student`.

**Expected result:** Labels are added to the bucket.

---

### Step 13 — Create the bucket

Review settings and click **Create**.

**Expected result:** The bucket is created and appears in the bucket list.

---

### Step 14 — Open the bucket

Click the bucket name in the bucket list.

**Expected result:** The bucket details page opens.

---

### Step 15 — Create a small test file on your computer

Create `cloudnative_test.txt` with test content on your local computer.

File content: `This is a test file for Cloud Storage Practical 3.`

**Expected result:** A small test file is ready for upload.

---

### Step 16 — Upload the test file

Click **Upload files** and select `cloudnative_test.txt`.

**Expected result:** The file appears in the object list.

---

### Step 17 — Open object details

Click the uploaded object name and observe metadata.

**Expected result:** Object metadata is visible.

---

### Step 18 — Copy the object URI

Find and copy URI like `gs://bucket-name/cloudnative_test.txt`

**Expected result:** The object URI is copied or written in your observation table.

---

### Step 19 — Download the object

Use the download option to download the file.

**Expected result:** The test file is downloaded successfully.

---

### Step 20 — Create a folder-like prefix

Click **Create folder** and name it `practical-files`.

**Expected result:** A folder-like prefix appears in the bucket.

---

### Step 21 — Upload another test file into the folder

Open `practical-files` folder and upload `notes.txt`.

**Expected result:** The second file appears under `practical-files`.

---

### Step 22 — Review permissions

Open **Permissions** tab; do **not** add public access.

**Expected result:** Bucket permissions are reviewed and no public access is added.

---

### Step 23 — Review lifecycle option

Find lifecycle management options; do **not** create complex rules.

**Expected result:** Lifecycle management option is identified.

---

### Step 24 — Delete uploaded objects

Delete `cloudnative_test.txt`, `notes.txt`, and `practical-files` prefix.

**Expected result:** The bucket becomes empty.

---

### Step 25 — Delete the bucket

Select bucket and click **Delete**; confirm by typing required text.

**Expected result:** The bucket is deleted.

---

### Step 26 — Confirm cleanup

Refresh **Buckets** page and confirm practical bucket is gone.

**Expected result:** No practical bucket remains in the bucket list.

---

## Quick Command Reference

| Purpose | Note |
|---------|------|
| Bucket name example | `cloudnative-practical-3-yourname-2026` |
| Object URI format | `gs://bucket-name/cloudnative_test.txt` |

---

## Safety Note

Do not add public access to the bucket. Delete all uploaded objects and the bucket after the practical to avoid Cloud Storage charges.
