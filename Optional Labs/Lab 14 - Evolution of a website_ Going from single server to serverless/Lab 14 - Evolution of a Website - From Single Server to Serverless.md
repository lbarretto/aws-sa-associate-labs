<div align="center">

<h1>🍦 Evolution of a Website: From Single Server to Serverless</h1>

**Hands-on lab: from a static site on S3 to a dynamic site on EC2 with a serverless DynamoDB database**

![S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white) ![Theme](https://img.shields.io/badge/Theme-Serverless%20Architecture-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Completed-2E7D32?style=flat-square)

![Goal](https://img.shields.io/badge/Goal-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Source](https://img.shields.io/badge/Source-Platform%20%E2%80%93%20AWS%20Skill%20Builder-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Language](https://img.shields.io/badge/Language-English%20(EN)-2E7D32?style=flat-square)

</div>

---

## 📑 Table of Contents

- [📖 About the Project](#-about-the-project)
- [🎯 Objectives](#-objectives)
- [🧩 Scenario](#-scenario)
- [🏗️ Architecture](#-architecture)
- [✅ Prerequisites](#-prerequisites)
- [📊 Results](#-results)
- [🔍 Validation](#-validation)
- [💡 Key Takeaways](#-key-takeaways)
- [☁️ AWS Services Covered](#️-aws-services-covered)
- [👤 Author](#-author)

---

## 📖 About the Project

In this lab, I followed the growth of a fictional ice cream shop and evolved its website architecture as the business demanded more. I started by publishing a static flavors page in an Amazon S3 bucket. Next, I verified the dynamic version, hosted on an EC2 instance with a LAMP stack and an inventory database. Finally, I faced the scenario where a viral video blew up the traffic and the local MySQL database could no longer keep up, so I migrated the data to Amazon DynamoDB.

It was a very clear way to see, in practice, why each stage of the evolution exists and which problem it solves.

> 💬 *Each architectural leap (static, dynamic, serverless) answers a real business need, and choosing the right managed service removes the scaling bottleneck before it turns into downtime.*

---

## 🎯 Objectives

1. 📦 Upload the files of a static website to an Amazon S3 bucket already prepared for hosting.
2. 🌐 Test the static site by opening the `index.html` object in the browser.
3. 🖥️ Verify the dynamic site running on an EC2 instance with a LAMP stack.
4. 🗄️ Add a new ice cream flavor to the Amazon DynamoDB `Products` table through the console.
5. 🔌 Connect to the EC2 instance through Session Manager and run the script that swaps MySQL for DynamoDB.
6. ✔️ Validate that the site now displays data coming from DynamoDB.

---

## 🧩 Scenario

AnyCompany Ice Cream needed a web presence and grew in three phases. In the first, a static site was enough. In the second, customers wanted to see the flavor of the day and know when something sold out, which called for dynamic content backed by a database. In the third, a sudden spike in visits overloaded the local MySQL database and caused errors for customers, which justified moving to a database that scales on its own. The environment came with much of the infrastructure ready, and my work focused on publishing, verifying, and migrating.

| Parameter | Value |
|---|---|
| AWS Region | Not stated in the lab guide (I kept the lab's default Region) |
| S3 bucket | Bucket with `s3htmlbucket` in its name |
| S3 website hosting | Enabled, with `index.html` as the index document |
| Bucket permission | Bucket policy allowing `s3:GetObject` |
| Static site content | `index.html`, `style.css`, and an `images` folder (from `static-site.zip`) |
| EC2 instance | Instance named `Ice Cream` |
| Dynamic site stack | Linux, Apache, MariaDB (MySQL), and PHP (LAMP) |
| Dynamic site access | HTTP (not HTTPS) through the instance's public IPv4 |
| DynamoDB table | `Products`, with `id` as the partition key |
| New item attributes | `id` = 1, `ProductFlavor` = Cinnamon-spiced Chocolate, `ProductPrice` = 7.99 |
| Instance access | Session Manager, via the Connect button in the EC2 console |
| Permissions | IAM policy and roles already adjusted for DynamoDB access |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    subgraph F1["🍦 Phase 1: Static site"]
        C1["👤 Client"] --> S3["🪣 Amazon S3<br/>s3htmlbucket<br/>index.html + css + images"]
    end

    subgraph F2["🖥️ Phase 2: Dynamic site"]
        C2["👤 Client"] --> EC2A["🖥️ Amazon EC2 'Ice Cream'<br/>Linux + Apache + PHP"]
        EC2A --> DB["🗄️ MariaDB / MySQL<br/>local on the instance"]
    end

    subgraph F3["⚡ Phase 3: Serverless database"]
        C3["👤 Client"] --> EC2B["🖥️ Amazon EC2 'Ice Cream'<br/>Linux + Apache + PHP"]
        EC2B --> DDB["⚡ Amazon DynamoDB<br/>Products table"]
        IAM["🔑 IAM<br/>access permissions"] -.-> EC2B
    end

    F1 --> F2 --> F3
```

I built the diagram as a three-phase timeline to make the evolution visible. In the first phase, the client gets static files straight from S3, with no server to manage. In the second, traffic reaches an EC2 instance where Apache runs PHP, which in turn queries the MySQL (MariaDB) database installed on the same machine. In the third, I kept the same web layer but replaced the local database with DynamoDB, which scales with demand. The EC2 instance's access to DynamoDB depends on IAM permissions, so I drew it as a dependency of the instance. I noticed the migration was partial: the database became serverless, but the web layer kept running on EC2.

---

## ✅ Prerequisites

- 🧠 Basic navigation of the AWS Management Console.
- 🪣 Familiarity with Amazon S3, including static website hosting and bucket policies.
- 🖥️ Basic familiarity with Amazon EC2 and the LAMP stack concept.
- 🗄️ Basic knowledge of relational (MySQL) and NoSQL (DynamoDB) databases.
- 💻 A local computer to download and unzip the `static-site.zip` file.
- 🔓 A browser without pop-up or script blockers that could prevent the lab from starting.

---

## 📊 Results

Since this lab does not use screenshots, I recorded below each test and action I performed, along with what I observed at every step.

| Test / Action Performed | Observed Result | Status |
|---|---|---|
| Downloaded `static-site.zip` and unzipped it into a local folder | I got `index.html`, `style.css`, and the `images` folder | ✅ |
| Uploaded all files and folders to the `s3htmlbucket` bucket | The console displayed the successful upload message | ✅ |
| Checked the bucket contents | `index.html` and `style.css` were at the root and the `images` folder held the ice cream picture | ✅ |
| Opened the `index.html` object URL in a new tab | The ice cream shop's static site loaded normally | ✅ |
| Located the `Ice Cream` instance in EC2 and copied its public IPv4 | I got the address needed to test the dynamic site | ✅ |
| Opened the public IPv4 in the browser using HTTP | The dynamic site loaded listing flavors and prices coming from the database | ✅ |
| Created the item in the DynamoDB `Products` table | The item was saved with `id`, `ProductFlavor`, and `ProductPrice` | ✅ |
| Connected to the `Ice Cream` instance through Session Manager | I got a terminal session straight from the browser | ✅ |
| Ran the migration script provided by the lab | The output showed the swap to the serverless `index.php` and the Apache restart | ✅ |
| Refreshed the dynamic site page | The site now displayed the Cinnamon-spiced Chocolate flavor at 7.99, coming from DynamoDB | ✅ |

---

## 🔍 Validation

| Status | Item Tested | Observed Result |
|---|---|---|
| ✅ | Static file upload to S3 | Upload completed with `index.html`, `style.css`, and `images` |
| ✅ | Static site via the object URL | Ice cream shop page displayed correctly |
| ✅ | Dynamic site on the EC2 instance | Flavors and prices returned by the MySQL database |
| ✅ | New item in the `Products` table | Flavor and price added to DynamoDB through the console |
| ✅ | Database migration | Script ran and Apache restarted successfully |
| ✅ | Site consuming DynamoDB | New flavor and price displayed after refreshing the page |

---

## 💡 Key Takeaways

- 🪣 **I learned in practice that** S3 handles static content hosting very well, but it depends on two things: website hosting enabled with an index document, and a bucket policy that allows reading the objects.
- 🖥️ **I understood the importance of** separating static from dynamic content: when the site needs to reflect stock and prices in real time, an application layer and a database become necessary.
- 📈 **I analyzed the impact of** keeping the database on the instance itself: it becomes the scaling bottleneck and the cause of errors when traffic explodes.
- ⚡ **I understood that** DynamoDB, being serverless, adjusts capacity to demand without me having to provision or manage database servers.
- 🔑 **I realized that** EC2 access to DynamoDB depends on IAM permissions, and that the lab delivered them already adjusted, which reinforces the logic of granting only the access that is needed.
- 🔌 **I saw the value of** Session Manager for reaching the instance through the console, without opening an inbound port for remote access.
- 🧠 **Relevance for the exam:** SAA-C03 tests choosing between S3 for static websites, EC2 for dynamic applications, and DynamoDB for databases with automatic scaling, as well as decoupling the database from the application layer, using managed services to reduce operational burden, and granting permissions through IAM with least privilege.

---

## ☁️ AWS Services Covered

![S3](https://img.shields.io/badge/Amazon%20S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon%20EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![DynamoDB](https://img.shields.io/badge/Amazon%20DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white) ![IAM](https://img.shields.io/badge/AWS%20IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![Systems Manager](https://img.shields.io/badge/Systems%20Manager-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

| Service | Role in the Lab |
|---|---|
| Amazon S3 | Hosted the ice cream shop's static website (HTML, CSS, and images) |
| Amazon EC2 | Ran the dynamic site with the LAMP stack (Linux, Apache, MariaDB, and PHP) |
| Amazon DynamoDB | Replaced the local MySQL as the serverless database for the `Products` table |
| AWS IAM | Provided the permissions for the instance to access DynamoDB |
| AWS Systems Manager (Session Manager) | Let me connect to the instance terminal through the console to run the migration script |

---

## 👤 Author

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Optional lab completed on the AWS Skill Builder platform 🚀</p>
