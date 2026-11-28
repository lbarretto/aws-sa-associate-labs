<div align="center">

<h1>🛡️ Building Highly Available Web Application</h1>

**Hands-on lab: multi-AZ WordPress with Aurora, EFS, Application Load Balancer, Auto Scaling and a chaos test with AWS FIS**

![AWS CloudFormation](https://img.shields.io/badge/AWS%20CloudFormation-IaC-E7157B?style=flat-square&logo=awscloudformation&logoColor=white) ![Amazon Aurora](https://img.shields.io/badge/Amazon%20Aurora-Database-3B48CC?style=flat-square&logo=amazonrds&logoColor=white) ![Amazon ElastiCache](https://img.shields.io/badge/Amazon%20ElastiCache-Cache-3B48CC?style=flat-square) ![Amazon EFS](https://img.shields.io/badge/Amazon%20EFS-Storage-569A31?style=flat-square) ![Application Load Balancer](https://img.shields.io/badge/Application%20Load%20Balancer-Networking-8C4FFF?style=flat-square) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2%20Auto%20Scaling-Compute-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS FIS](https://img.shields.io/badge/AWS%20FIS-Chaos%20Engineering-E7157B?style=flat-square) ![Theme](https://img.shields.io/badge/Theme-High%20Availability-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Completed-2E7D32?style=flat-square)

![Goal](https://img.shields.io/badge/Goal-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Source](https://img.shields.io/badge/Source-Platform%20%E2%80%93%20AWS%20Skill%20Builder-232F3E?style=flat-square) ![Language](https://img.shields.io/badge/Language-English-2E7D32?style=flat-square)

</div>

---

## 📑 Table of Contents

- [📖 About the Project](#-about-the-project)
- [🎯 Objectives](#-objectives)
- [🧩 Scenario](#-scenario)
- [🏗️ Architecture](#%EF%B8%8F-architecture)
- [✅ Prerequisites](#-prerequisites)
- [📊 Results](#-results)
- [🔍 Validation](#-validation)
- [💡 Key Takeaways](#-key-takeaways)
- [☁️ AWS Services Covered](#%EF%B8%8F-aws-services-covered)
- [👤 Author](#-author)

---

## 📖 About the Project

In this lab, I built a WordPress application designed to stay online even if an entire Availability Zone fails. I started with the network, provisioned with AWS CloudFormation, and then built each layer of the application separately: an Aurora database across two AZs, a Memcached cache, a shared file system on EFS, a load balancer and an Auto Scaling group that launches the servers from a launch template.

At the end, instead of just claiming the architecture was resilient, I tested that hypothesis: I used the AWS Fault Injection Simulator to terminate the instances in one AZ and watched the site keep responding while Auto Scaling rebuilt the capacity.

> 💬 *I learned firsthand that high availability is not a single feature: it comes from combining redundant layers across more than one AZ, and it is only truly proven when I cause the failure myself.*

---

## 🎯 Objectives

1. 🧱 Provision the application network with a CloudFormation template.
2. 🗄️ Create an Amazon Aurora MySQL-compatible cluster with a replica in another AZ.
3. ⚡ Create an Amazon ElastiCache for Memcached cluster with two nodes.
4. 📂 Create an Amazon EFS file system with mount targets in two AZs.
5. ⚖️ Create a target group and an internet-facing Application Load Balancer.
6. 🖥️ Generate the WordPress launch template with a second CloudFormation template.
7. 📈 Create an Auto Scaling group with a target tracking policy and reach WordPress through the load balancer.
8. 💥 Validate high availability with a chaos experiment in the AWS Fault Injection Simulator.

---

## 🧩 Scenario

I needed to deliver a WordPress application that tolerates the loss of an Availability Zone without downtime the user would notice. The hypothesis I tested was: if an AZ has an outage and its instances stop, the load balancer sends traffic to the other AZ and Auto Scaling launches new instances to keep the capacity.

| Parameter | Value |
|---|---|
| Platform | AWS Skill Builder (SPL-TF-200-CPHAWA-1) |
| AWS Region | US West (Oregon) – `us-west-2`, as in the guide's examples (Region not changed) |
| Network stack | `VPCStack` (`Task1TemplateUrl` template) |
| VPC | `LabVPC`, with public subnets (`PublicSubnet1` and `PublicSubnet2`) and application subnets (`AppSubnet1` and `AppSubnet2`) |
| Database | Aurora MySQL, cluster `MyDBCluster`, `db.t3.medium` class, writer and replica in different AZs |
| Initial database / user | `WPDatabase` / `admin` |
| Cache | ElastiCache Memcached `MyWPCache`, `cache.t3.micro`, 2 nodes |
| File system | EFS `myWPEFS`, with mount targets in `AppSubnet1` and `AppSubnet2` |
| Target group | `myWPTargetGroup`, health check on `/wp-login.php` |
| Load balancer | `myWPAppALB`, HTTP listener on 80, in `PublicSubnet1` and `PublicSubnet2` |
| Launch template | `LabLaunchTemplate`, created by the `WPLaunchConfigStack` stack (`t3.medium`) |
| Auto Scaling | `WP-ASG`: desired 2, minimum 2, maximum 4, in the `AppSubnet1` and `AppSubnet2` subnets |
| WordPress administrator | `wpadmin` |
| Chaos experiment | `TerminateInstancesinAZ`, which terminates the `wp-ha-app` instances in the AZ ending in "a" |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    USR["👤 Users"] -- "HTTP 80" --> ALB["⚖️ Application Load Balancer<br/>myWPAppALB<br/>PublicSubnet1 and PublicSubnet2"]
    ALB --> TG["🎯 Target group<br/>myWPTargetGroup<br/>health check /wp-login.php"]
    TG --> ASG["📈 Auto Scaling WP-ASG<br/>min 2 · desired 2 · max 4<br/>AppSubnet1 and AppSubnet2"]
    ASG --> EC2["🖥️ EC2 instances running WordPress<br/>t3.medium · LabLaunchTemplate"]
    EC2 -- "port 3306" --> DB["🗄️ Aurora MySQL<br/>MyDBCluster<br/>writer + replica in another AZ"]
    EC2 -- "NFS" --> EFS["📂 Amazon EFS<br/>myWPEFS<br/>mount targets in 2 AZs"]
    DB -.-> CACHE["⚡ ElastiCache Memcached<br/>MyWPCache · 2 nodes"]
    CFN["🧱 CloudFormation<br/>VPCStack and WPLaunchConfigStack"] -. "network and launch template" .-> ASG
    FIS["💥 AWS FIS<br/>TerminateInstancesinAZ"] -. "terminates instances in AZ a" .-> EC2
```

I structured the architecture in layers, each redundant across two AZs. The user enters through the Application Load Balancer, which sits in the public subnets and forwards traffic to the target group. The Auto Scaling group keeps between two and four WordPress instances in the application subnets, created from the launch template. The instances write to the Aurora cluster, which has a replica in another AZ, and share the site files through EFS, so any instance can serve any request. The cache layer was provisioned alongside the database. The dotted lines show the role of CloudFormation, which created the network and the launch template, and of FIS, which injects the failure by taking down the instances of one AZ.

---

## ✅ Prerequisites

- Access to lab SPL-TF-200-CPHAWA-1 on the AWS Skill Builder platform (started with *Start Lab* and opened with *Open Console*).
- The `Task1TemplateUrl`, `Task6TemplateUrl` and `LabPassword` values, shown in the lab's own panel.
- A text editor to keep the writer endpoint, the database user and name, the EFS ID and the load balancer DNS.
- A valid email address for the WordPress administrator.
- Use restricted to the services the environment allows.

---

## 📊 Results

I documented this lab based on the checkpoints in the guide itself, since I did not attach screenshots. Each section below shows what I configured and the result expected and confirmed at the task's checkpoint.

### 1. Network with CloudFormation

I created the `VPCStack` stack pointing to the `Task1TemplateUrl` template, with default parameters, and waited for the `CREATE_COMPLETE` status (up to 5 minutes). I then walked through the Resources, Events and Outputs tabs: CloudFormation works out the creation order on its own (the VPC before the subnets, for example) and the Outputs hold values useful for the following tasks. The guide does not list the stack's resources, but later tasks use `LabVPC`, the public and application subnets, the database and cache subnet groups and the security groups of each layer, all already in place at this point.

### 2. Amazon Aurora database

I created the cluster through the full configuration, choosing the Aurora MySQL-compatible engine and the Production template:

| Setting | Value |
|---|---|
| Cluster type | Provisioned, *burstable* classes, `db.t3.medium` |
| Identifier / user | `MyDBCluster` / `admin` (self-managed credentials, password `LabPassword`) |
| Multi-AZ | Create an Aurora replica in a different AZ |
| Network | `LabVPC`, subnet group `labdbsubnetgroup`, public access **No** |
| Security group | Only the `RDSSecurityGroup` (I removed the default) |
| Port | `3306` |
| Enhanced monitoring | Disabled |
| Initial database | `WPDatabase` |
| Encryption | AWS owned KMS key (SSE-RDS) |
| Automatic minor upgrade | Disabled |
| Deletion protection | Disabled |

The cluster ended up with two instances, each in a different AZ, and took up to 5 minutes to become available. I then saved the metadata that Task 6 would require: the writer instance endpoint, the master user name and the initial database name (read from the writer instance's configuration).

### 3. Amazon ElastiCache for Memcached cache

I created a node-based cluster named `MyWPCache`, with `cache.t3.micro` and 2 nodes, using the existing subnet group `cachesubnetgroup` and the `ElastiCacheSecurityGroup`. The console confirmed the cluster creation. The goal of this layer is to hold frequent queries, improve HTTP response time and take load off the database.

### 4. Amazon EFS file system

I created the `myWPEFS` file system through the Customize option, with automatic backups disabled and the tag `Name = myWPEFS`. For networking, I chose `LabVPC` and created two mount targets, one in the AZ ending in "a" with `AppSubnet1` and another in the AZ ending in "b" with `AppSubnet2`, both with the `EFSMountTargetSecurityGroup` in place of the default group. I skipped the file system policy, which is not needed in the lab. When the state became *Available*, I copied the file system ID (format `fs-xxxxxxxx`).

### 5. Target group and Application Load Balancer

I first created the Instances-type target group and then the load balancer:

| Resource | Configuration |
|---|---|
| Target group | `myWPTargetGroup`, Instances type, `LabVPC` |
| Health check | Path `/wp-login.php`; healthy threshold 2, unhealthy threshold 10, timeout 50 s, interval 60 s |
| Load balancer | `myWPAppALB` (Application Load Balancer), `LabVPC` |
| Subnets | `PublicSubnet1` and `PublicSubnet2`, one in each AZ |
| Security group | `AppInstanceSecurityGroup` (I removed the default) |
| Listener | HTTP:80, forwarding to `myWPTargetGroup` |

The target group was left with no registered targets, because Auto Scaling registers them later. The load balancer went from *Provisioning* to *Active* after a few minutes, and I copied its DNS name.

### 6. Launch template with CloudFormation

I created the `WPLaunchConfigStack` stack with the `Task6TemplateUrl` template. It deploys the WordPress user data into an EC2 launch template, already with the EFS mount points and the Aurora settings. The parameters I filled in were:

| Parameter | What I provided |
|---|---|
| Database name | `WPDatabase` (the initial database, not the cluster name) |
| Database endpoint | Writer endpoint copied in Task 2 |
| Database user and password | Master user copied in Task 2 and `LabPassword` |
| WordPress administrator | User `wpadmin`, password `LabPassword` and a valid email |
| Instance type | `t3.medium` (default) |
| `ALBDnsName` | Load balancer DNS copied in Task 5 |
| `LatestAmiId` | Default value |
| `WPElasticFileSystemID` | EFS ID copied in Task 4 |

The stack reached `CREATE_COMPLETE` within 5 minutes, and the Resources tab listed what was created, including the `LabLaunchTemplate` used in the next task.

### 7. Auto Scaling and WordPress access

I created the `WP-ASG` group from the `LabLaunchTemplate` template, in `LabVPC`, in the `AppSubnet1` and `AppSubnet2` subnets. I attached the group to the existing load balancer, choosing the `myWPTargetGroup` target group, and enabled Elastic Load Balancing health checks with the default grace period of 300 seconds.

| Setting | Value |
|---|---|
| Desired / minimum / maximum capacity | 2 / 2 / 4 |
| Automatic scaling | Target tracking scaling policy |
| Group metrics | Collection enabled in CloudWatch |
| Tag | `Name = wp-ha-app` |

I checked the group's activity: two EC2 instances were launched and reached the `InService` lifecycle state. In the target group, the targets turned **Healthy** within 5 minutes. To reach the application, I took the load balancer DNS name and appended `/wp-login.php`, opened the URL in the browser and signed in with the user `wpadmin` and the `LabPassword`. The WordPress admin dashboard was displayed, and I left that tab open for the final test.

### 8. Chaos test with the AWS Fault Injection Simulator

Before running the experiment, I stated the hypothesis: if an AZ goes down, the site stays available, the load balancer sends traffic to the other AZ and Auto Scaling replaces the instances. I then created the `TerminateInstancesinAZ` experiment template:

| Setting | Value |
|---|---|
| Description | `Terminate instances in an AZ to simulate AZ outage` |
| Scope | This AWS account |
| Action | `TerminateInstances` (`aws:ec2:terminate-instances`) |
| Target by tag | `Name = wp-ha-app` |
| Filter 1 | `Placement.AvailabilityZone` = Region + "a" (`us-west-2a`) |
| Filter 2 | `State.Name` = `running` |
| IAM role | `FISRole`, already existing |
| Stop condition | None (I confirmed by typing `create`) |

I started the experiment by typing `start` in the confirmation and waited for the status to change to *Completed*. I then refreshed the WordPress tab and the site kept loading normally. In the `WP-ASG` group, the Activity tab showed the instance in the AZ ending in "a" leaving service and new instances being launched to make up for the lost capacity. Detection by the health check can take a few minutes, so I kept refreshing the list until I saw the change. The application recovered from the simulated AZ failure and returned to the desired capacity within a few minutes.

---

## 🔍 Validation

| Status | Item Tested | Observed Result |
|---|---|---|
| ✅ | Network provisioned | `VPCStack` in `CREATE_COMPLETE`, with resources, events and outputs reviewed |
| ✅ | Multi-AZ Aurora | `MyDBCluster` cluster available with two instances in different AZs |
| ✅ | ElastiCache | `MyWPCache` cluster with 2 nodes created successfully |
| ✅ | Shared EFS | `myWPEFS` in *Available* state with mount targets in two AZs |
| ✅ | Target group | `myWPTargetGroup` created with a health check on `/wp-login.php` |
| ✅ | Application Load Balancer | `myWPAppALB` in *Active* state and DNS name obtained |
| ✅ | Launch template | `WPLaunchConfigStack` in `CREATE_COMPLETE` with the `LabLaunchTemplate` |
| ✅ | Auto Scaling | `WP-ASG` with 2 instances in `InService` |
| ✅ | Target health | Target group instances with **Healthy** status |
| ✅ | WordPress application | `/wp-login.php` page reachable through the load balancer DNS and `wpadmin` login completed |
| ✅ | FIS experiment | `TerminateInstancesinAZ` experiment started and with *Completed* status |
| ✅ | Resilience to AZ failure | Site kept loading and Auto Scaling replaced the instances of the affected AZ |

---

## 💡 Key Takeaways

- 🧱 **I learned the multi-AZ layered architecture in practice:** load balancer, servers, database and shared storage were spread across two AZs, so losing one does not take the application down.
- 🗄️ **I understood Aurora with a replica in another AZ:** the cluster has a writer and a reader in different AZs, which gives the database resilience without me managing replication by hand.
- 📂 **I grasped the role of EFS in stateless servers:** since the WordPress files live on the shared file system, any new instance sees the same content and Auto Scaling can create and remove them freely.
- 🔐 **I noticed the chaining of security groups:** each layer (database, cache, EFS and application) uses its own security group, which limits access to what is strictly needed.
- ⏱️ **I analyzed the effect of the health check parameters:** with an unhealthy threshold of 10 and a 60-second interval, detecting a bad instance is not immediate, which is why the guide warns that recovery takes a few minutes.
- 📈 **I understood the target tracking policy:** with a minimum capacity of 2 and a maximum of 4, the group adjusts the number of instances to the load and replaces any that are lost.
- 💥 **I saw the value of chaos engineering:** stating a hypothesis and testing it with FIS gives more confidence than assuming the architecture is resilient. In a real environment, I would add a stop condition to the experiment, which the lab leaves out.
- 🔎 **I observed a design detail:** the launch template parameters receive the database endpoint, the EFS and the load balancer DNS, but not the cache endpoint, so the guide provisions ElastiCache without showing WordPress configured to use it.
- 🧠 **Relevance for the exam:** SAA-C03 tests resilient, highly available architectures; combining ALB, multi-AZ Auto Scaling, Aurora Multi-AZ, shared EFS and a cache, and understanding how to test resilience, comes up often in solution design questions.

---

## ☁️ AWS Services Covered

<div align="center">

![AWS CloudFormation](https://img.shields.io/badge/AWS%20CloudFormation-E7157B?style=for-the-badge&logo=awscloudformation&logoColor=white) ![Amazon VPC](https://img.shields.io/badge/Amazon%20VPC-8C4FFF?style=for-the-badge) ![Amazon Aurora](https://img.shields.io/badge/Amazon%20Aurora-3B48CC?style=for-the-badge&logo=amazonrds&logoColor=white) ![Amazon ElastiCache](https://img.shields.io/badge/Amazon%20ElastiCache-3B48CC?style=for-the-badge) ![Amazon EFS](https://img.shields.io/badge/Amazon%20EFS-569A31?style=for-the-badge) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic%20Load%20Balancing-8C4FFF?style=for-the-badge) ![Amazon EC2](https://img.shields.io/badge/Amazon%20EC2-FF9900?style=for-the-badge&logo=amazonec2&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2%20Auto%20Scaling-FF9900?style=for-the-badge&logo=amazonec2&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-E7157B?style=for-the-badge&logo=amazoncloudwatch&logoColor=white) ![AWS FIS](https://img.shields.io/badge/AWS%20FIS-E7157B?style=for-the-badge) ![IAM](https://img.shields.io/badge/IAM-DD344C?style=for-the-badge)

</div>

| Service | Role in the Lab |
|---|---|
| 🧱 **AWS CloudFormation** | Provisions the network (`VPCStack`) and the WordPress launch template (`WPLaunchConfigStack`) |
| 🌐 **Amazon VPC** | `LabVPC` with public and application subnets across two AZs |
| 🗄️ **Amazon Aurora (RDS)** | MySQL database for WordPress, with a writer and a replica in different AZs |
| ⚡ **Amazon ElastiCache** | 2-node Memcached cluster as a cache layer |
| 📂 **Amazon EFS** | Storage shared across the instances, with mount targets in two AZs |
| ⚖️ **Elastic Load Balancing** | Application Load Balancer and target group with a health check |
| 🖥️ **Amazon EC2** | WordPress servers created from the launch template |
| 📈 **EC2 Auto Scaling** | `WP-ASG` group, between 2 and 4 instances, with a target tracking policy |
| 📊 **Amazon CloudWatch** | Metrics of the Auto Scaling group and the instances |
| 💥 **AWS Fault Injection Simulator** | Experiment that terminates the instances of one AZ to test resilience |
| 🔑 **AWS IAM** | `FISRole`, the role FIS uses to run the experiment |

---

## 👤 Author

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Optional lab completed on the AWS Skill Builder platform 🚀</p>