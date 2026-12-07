# Practical 4 Commands — Create Users, Roles, and Permissions

**Lab:** Practical 4: Create Users, Roles, And Permissions  

**Cloud Native Architecture — Practical 4**  
Understand Google Cloud Identity and Access Management, add a principal to a project, assign a limited role, verify access, create a service account, understand custom roles, and remove access after the practical.

---

## Step-by-Step Commands

### Step 1 — Open Google Cloud Console

Open `https://console.cloud.google.com` and sign in.

**Expected result:** Google Cloud Console opens successfully.

---

### Step 2 — Select the correct project

Use project selector to choose the practical project.

**Expected result:** The correct project is selected.

---

### Step 3 — Open IAM and Admin

Search for IAM and open **IAM and Admin**.

**Expected result:** IAM and Admin page opens.

Open: `https://console.cloud.google.com/iam-admin`

---

### Step 4 — Open the IAM page

In IAM and Admin click **IAM**.

**Expected result:** The IAM policy list is visible.

Open: `https://console.cloud.google.com/iam-admin/iam`

---

### Step 5 — Observe existing principals

Review principal names, types, assigned roles, and inherited roles.

**Expected result:** Existing access entries are identified.

---

### Step 6 — Identify basic roles

Look for **Owner**, **Editor**, and **Viewer** roles.

**Expected result:** You can identify whether basic roles exist in the project.

---

### Step 7 — Plan the access to grant

Choose limited predefined role **Storage Object Viewer** for the lab.

**Expected result:** The role to grant is selected.

---

### Step 8 — Add a principal

Click **Grant Access** or **Add principal**; enter test user email.

**Expected result:** The principal email is entered.

---

### Step 9 — Assign a predefined role

Search and select **Cloud Storage > Storage Object Viewer**.

**Expected result:** The Storage Object Viewer role is selected.

---

### Step 10 — Avoid basic roles

Do **not** select Owner, Editor, or Viewer unless instructed.

**Expected result:** No broad basic role is selected for the test principal.

---

### Step 11 — Optional condition for temporary access

Add IAM condition with expiry date if instructed by teacher.

**Expected result:** Condition is added only if instructed.

---

### Step 12 — Save the role binding

Click **Save** to update the IAM allow policy.

**Expected result:** The principal appears in the IAM list with the selected role.

---

### Step 13 — Verify the assigned role

Search IAM list for principal; confirm Storage Object Viewer role.

**Expected result:** The correct role is visible for the principal.

---

### Step 14 — Understand effective access

Check if principal has other direct or inherited roles.

**Expected result:** You understand that multiple role bindings can combine to create broader access.

---

### Step 15 — Open Roles page

In IAM and Admin open **Roles**.

**Expected result:** The Roles page opens.

Open: `https://console.cloud.google.com/iam-admin/roles`

---

### Step 16 — Search for a predefined role

Search for **Storage Object Viewer** and view role details.

**Expected result:** Permissions included in the predefined role are visible.

---

### Step 17 — Observe permissions in the role

Read permissions listed in the role such as `storage.objects.get`.

**Expected result:** You can identify that the role contains multiple permissions.

---

### Step 18 — Understand custom roles

Locate custom role creation option but do **not** create unless instructed.

**Expected result:** You can identify where custom roles are managed.

---

### Step 19 — Open Service Accounts

In IAM and Admin open **Service Accounts**.

**Expected result:** The Service Accounts page opens.

Open: `https://console.cloud.google.com/iam-admin/serviceaccounts`

---

### Step 20 — Create a service account

Click **Create service account**; name `cloudnative-practical-sa`.

**Expected result:** Service account basic details are entered.

---

### Step 21 — Grant limited role to service account

Grant **Storage Object Viewer** or skip role granting as instructed.

**Expected result:** The service account is created with limited or no project role.

---

### Step 22 — Avoid creating service account keys

Do **not** create or download service account key file.

**Expected result:** No unnecessary service account key is created.

---

### Step 23 — Review service account details

Review email, description, permissions, and Keys tab.

**Expected result:** Service account information is reviewed.

---

### Step 24 — Remove test user access

Go to IAM, find test principal, remove Storage Object Viewer binding.

**Expected result:** The test principal no longer has the lab role.

---

### Step 25 — Delete the service account

Select `cloudnative-practical-sa` and click **Delete**; confirm.

**Expected result:** The test service account is deleted.

---

### Step 26 — Review IAM recommendations if available

Search for **IAM Recommender** or check recommendations in console.

**Expected result:** You can identify where IAM recommendations may appear.

Open: `https://console.cloud.google.com/iam-admin/recommender`

---

### Step 27 — Review Policy Analyzer if available

Search for **Policy Analyzer** and open if available.

**Expected result:** You can identify Policy Analyzer or understand its purpose.

Open: `https://console.cloud.google.com/iam-admin/analyzer`

---

### Step 28 — Final access check

Confirm test user access removed, service account deleted, no broad roles granted.

**Expected result:** No unnecessary practical IAM access remains.

---

## Quick Command Reference

| Purpose | Note |
|---------|------|
| Predefined role | `Storage Object Viewer` |
| Service account name | `cloudnative-practical-sa` |
| IAM page URL | `https://console.cloud.google.com/iam-admin/iam` |
| Roles page URL | `https://console.cloud.google.com/iam-admin/roles` |
| Service Accounts URL | `https://console.cloud.google.com/iam-admin/serviceaccounts` |

---

## Safety Note

Do not select broad basic roles (Owner, Editor, Viewer) for test principals. Do not create or download service account key files. Remove test user access and delete the service account after the practical.
