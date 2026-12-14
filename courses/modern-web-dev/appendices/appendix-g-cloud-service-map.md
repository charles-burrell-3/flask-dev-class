| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|

# Appendix F: Cloud service map

TaskTrail runs on Google Cloud in this course. The same ideas exist on the other two big clouds, under
different names. This appendix shows what each Google Cloud service is called on **AWS** and **Azure**,
and how the TaskTrail design would look on each.

If you ever work somewhere that uses AWS or Azure, this is your translation sheet. The skills you learn
in Modules 11 to 13 carry over: a container image, an identity with only the permissions it needs, a
managed database, a secret store, and a pipeline that deploys when you merge.

## Read this first

- **Closest equivalent, not identical.** Every pairing is a rough match. Each cloud makes different
  choices about networking, pricing, defaults and limits.
- **Check before you rely on it.** Rows marked with a dagger (†) are not confirmed against that cloud's own
  documentation. Names and features change, so confirm on the vendor's site.
- **What is confirmed.** Cloud Run, Cloud SQL, Secret Manager, Artifact Registry, Cloud Build, Cloud
  Storage and Cloud Logging match the service-comparison table that Google publishes ("Compare AWS and
  Azure services to Google Cloud").
- **No prices.** Prices differ by region and change often. Use each cloud's pricing pages.

## Figure F-1: the services side by side

![TaskTrail's services side by side on Google Cloud, AWS and Azure](../../images/service-map.png)

The same table in text form, with the lesson where each Google Cloud service appears:

| The job                 | Google Cloud                        | AWS                                      | Azure                                      | Lesson     |
|-------------------------|-------------------------------------|------------------------------------------|--------------------------------------------|------------|
| Project and billing     | Project                             | Account (billing at the payer account) † | Subscription plus a resource group         | 11.2       |
| Turn a service on       | Enable the API                      | Usually nothing to enable †              | Register the resource provider †           | 11.2       |
| Who may do what         | IAM role binding                    | IAM policy †                             | Role assignment (RBAC) †                   | 11.3       |
| Identity for the app    | Service account (attached, no keys) | IAM role (instance role)                 | Managed identity                           | 11.3       |
| Image storage           | Artifact Registry                   | Amazon ECR                               | Azure Container Registry                   | 11.4       |
| Run the container       | Cloud Run                           | AWS App Runner (or Fargate, Lambda)      | Azure Container Apps                       | 11.4       |
| PostgreSQL database     | Cloud SQL for PostgreSQL            | Amazon RDS for PostgreSQL                | Azure Database for PostgreSQL              | 11.5       |
| Secrets                 | Secret Manager                      | AWS Secrets Manager                      | Azure Key Vault                            | 11.5       |
| Build and deploy        | Cloud Build plus a trigger          | CodeBuild and CodePipeline               | GitHub Actions or Azure Pipelines          | 11.6       |
| Link to GitHub          | Cloud Build GitHub connection       | CodeConnections †                        | GitHub Actions app or service connection † | 11.6       |
| Storage for state       | Cloud Storage bucket                | Amazon S3                                | Azure Blob Storage                         | 11.7       |
| Logs                    | Cloud Logging                       | CloudWatch Logs                          | Azure Monitor Logs                         | 11.4, 11.6 |
| Spending alert          | Budget alert                        | AWS Budgets †                            | Cost Management budget †                   | 11.2       |
| Command-line tool       | `gcloud`                            | `aws` †                                  | `az` †                                     | 11.2       |
| Terraform state backend | `gcs`                               | `s3` †                                   | `azurerm` †                                | 12         |

## Figures F-2 to F-4: the same app on three clouds

These three diagrams use the same layout, so you can flip between them. Compare the boxes in the same
position. Blue boxes do the same job as the matching box on the Google Cloud diagram. **Yellow boxes are
pieces that cloud needs and the Google Cloud design did not.**

### Figure F-2: Google Cloud (the design you build in this course)

![TaskTrail on Google Cloud](../../images/architecture-gcp.png)

On this diagram, yellow means "set up by hand" and blue means "created by Terraform". On F-3 and F-4,
yellow means something different, so read each legend.

### Figure F-3: AWS

![TaskTrail on AWS](../../images/arch-aws.png)

### Figure F-4: Azure

![TaskTrail on Azure](../../images/arch-azure.png)

## What is the same everywhere

| Idea                                                   | Google Cloud                      | AWS                        | Azure                                            |
|--------------------------------------------------------|-----------------------------------|----------------------------|--------------------------------------------------|
| The app runs as a **container image** you build once   | Cloud Run                         | App Runner                 | Container Apps                                   |
| Images live in a **private registry**                  | Artifact Registry                 | ECR                        | Container Registry                               |
| The app gets an **identity**, not a password file      | Service account                   | IAM role                   | Managed identity                                 |
| The identity gets **only the roles it needs**          | Cloud SQL Client, Secret Accessor | Policies on the role       | Roles such as AcrPull and Key Vault Secrets User |
| **Secrets** live outside the code and the image        | Secret Manager                    | Secrets Manager            | Key Vault                                        |
| A **pipeline** builds and deploys on a merge to `main` | Cloud Build trigger               | CodePipeline and CodeBuild | GitHub Actions or Azure Pipelines                |
| **Infrastructure as code** describes all of it         | Terraform                         | Terraform                  | Terraform                                        |

That is why Terraform is worth learning. The provider and the resource names change, but the way of
working does not.

## What is different (the parts that trip people up)

### 1. Reaching the database

- **Google Cloud:** Cloud Run connects to Cloud SQL through a built-in connection, a socket under
  `/cloudsql/`. You grant the **Cloud SQL Client** role and set the connection name. There is no network
  to design for the default setup (Lesson 11.5).
- **AWS:** the database normally lives inside a **VPC** (a private network). A container service such as
  App Runner needs a **VPC connector** to reach it, plus subnets and a security group. † That is the
  yellow box on F-3.
- **Azure:** Azure Database for PostgreSQL is reached through a firewall rule or through private network
  access. † You decide which. That is the yellow box on F-4.

If you only remember one difference, remember this one. On AWS and Azure you design some networking
before the app can talk to its database.

### 2. Scaling down to zero

- **Cloud Run** can scale to zero instances, so an idle app costs almost nothing for compute.
- **Azure Container Apps** lists scale to zero as its default configuration.
- **AWS App Runner** keeps a number of provisioned instances. AWS's pricing page says you are billed for
  the memory of a provisioned instance while it is idle, and a service can be paused and resumed. If scale
  to zero matters to you, check AWS's current pricing and consider other AWS compute options.

### 3. Secrets

- **Google Cloud:** Cloud Run reads Secret Manager secrets at instance start (Lesson 11.5).
- **AWS:** App Runner can expose Secrets Manager (or Parameter Store) values as environment variables. The
  service needs an **instance role** with permission to read them.
- **Azure:** Container Apps can use secrets backed by Key Vault, through its managed identity. †

### 4. Pulling images

On Google Cloud, Cloud Run in the same project can normally pull from Artifact Registry without extra setup.
On AWS and Azure, plan to give the service explicit permission to pull from ECR or the Container Registry. †
On AWS that is often a separate **access role** for App Runner, and on Azure it is the **AcrPull** role.

### 5. Switching services on

Google Cloud makes you **enable each API** in a project (Lesson 11.2). AWS generally has no equivalent
step. † Azure has **resource provider registration**, which is a little similar, and many are registered
for you. †

### 6. Where the building blocks live

| Idea                                          | Google Cloud           | AWS          | Azure                               |
|-----------------------------------------------|------------------------|--------------|-------------------------------------|
| Top-level container for billing and resources | Project                | Account      | Subscription                        |
| Folder-like grouping inside it                | Labels and folders     | Tags         | **Resource group** (required)       |
| Region choice                                 | Per resource, set once | Per resource | Per resource and per resource group |

On Azure, every resource lives in a **resource group**, which you create first. † Think of it as the
folder that you can delete to remove everything inside.

### 7. Connecting to GitHub

All three clouds can build from a GitHub repository, but each connects differently. Google Cloud needs the
manual GitHub authorisation you did in Lesson 11.6. AWS uses **CodeConnections** (an app you install on
GitHub). † Azure offers GitHub Actions (the pipeline runs on GitHub) or Azure Pipelines. †

## If you had to move TaskTrail

This is a map of the work, not a tutorial. Roughly, you would:

1. Keep the Flask app, the Dockerfile and the tests exactly as they are. They don't depend on a cloud.
2. Change `DATABASE_URL` and the secret names. The app reads them from the environment (Module 8).
3. Replace the Cloud SQL socket URL with a normal host, port and password URL for the new database.
4. Rewrite the Terraform with the other provider's resources, or use its native tools.
5. Rewrite `cloudbuild.yaml` for the new pipeline.
6. Keep every habit: no keys in Git, one identity per job, destroy what you are not using.

Steps 1 and 2 are why Module 8 mattered. An app that reads its settings from the environment moves easily.

## Where to check the details

Use each vendor's own pages, and treat this appendix as a starting point only.

| Cloud        | What to search for                                                                                                                   |
|--------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Google Cloud | "Compare AWS and Azure services to Google Cloud" in Google's documentation                                                           |
| AWS          | "AWS App Runner", "Amazon RDS for PostgreSQL", "AWS Secrets Manager", "AWS CodeConnections"                                          |
| Azure        | "Azure Container Apps", "Azure Database for PostgreSQL flexible server", "Azure Key Vault", "managed identities for Azure resources" |

## Check yourself

1. Which AWS service plays the part of Cloud Run in the diagram? Which one on Azure?
2. What do the yellow boxes on the AWS and Azure diagrams have in common?
3. Which cloud's default design needs a private network before the app can reach its database?
4. A Google Cloud service account is attached to a Cloud Run service. What do you call the same idea on
   AWS and on Azure?
5. Which of the three container services lists scale to zero as its default, and what does AWS App
   Runner do differently?
6. Why does the Flask code not need to change when the app moves from one cloud to another?
7. Name two things on the "what is the same everywhere" table that you already do in Modules 11 and 12.

<details>
<summary>Answers</summary>

1. AWS App Runner (or Fargate or Lambda for other designs). Azure Container Apps.
2. They are the networking you have to set up for the database connection.
3. AWS, with Azure also needing a network decision. Google Cloud's default connection needs none.
4. An IAM role (an instance role) on AWS, and a managed identity on Azure.
5. Azure Container Apps. App Runner keeps provisioned instances and bills for their memory while idle.
6. The app reads its settings from environment variables, so only the values change.
7. For example: an attached identity with limited roles, secrets held outside the code, and an image in a
   private registry.

</details>

| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|
