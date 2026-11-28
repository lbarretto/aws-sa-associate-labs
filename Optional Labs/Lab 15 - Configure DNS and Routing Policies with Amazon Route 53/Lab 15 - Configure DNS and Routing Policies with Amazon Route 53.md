<div align="center">

<h1>🧭 Lab 15 – Configure DNS and Routing Policies with Amazon Route 53</h1>

**Hands-on lab: private hosted zone, DNS records, health checks, and simple routing to an Application Load Balancer**

![Route 53](https://img.shields.io/badge/Amazon-Route%2053-8C4FFF?style=flat-square&logo=amazonroute53&logoColor=white) ![ELB](https://img.shields.io/badge/Elastic%20Load%20Balancing-ALB-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Theme](https://img.shields.io/badge/Theme-DNS%20%26%20Routing-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Completed-2E7D32?style=flat-square)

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

In this lab, I took the role of a network engineer at a fictional company that needed secure, reliable internal DNS resolution for its AWS infrastructure without exposing private resources to the public Internet. To do that, I created a private hosted zone in Amazon Route 53, registered the servers' records, and used several command-line tools to understand, in practice, how each name gets resolved.

Then I implemented two kinds of health checks: one based on a CloudWatch alarm to monitor a private resource, and another that probes a public endpoint directly. I closed the lab with an alias record pointing to an Application Load Balancer using simple routing, and compared the behavior of private DNS with public access.

> 💬 *A private hosted zone only answers inside the VPCs associated with it, which is why the same resource can have an internal name that a regular browser can never resolve.*

---

## 🎯 Objectives

1. 🔒 Create a private hosted zone in Route 53 and associate it with a VPC to manage internal DNS.
2. 🧪 Test web server connectivity and reachability with network and DNS tools.
3. 📝 Configure DNS records for private and public endpoints, using A records and alias records.
4. ❤️‍🩹 Implement and compare health checks for private (CloudWatch-based) and public (endpoint-based) resources.
5. ⚖️ Configure a simple routing policy with target health evaluation for an Application Load Balancer.
6. 🔍 Understand why names from a private zone do not resolve outside the VPC.

---

## 🧩 Scenario

The company wanted its own domain names for internal resources while keeping them out of reach of the Internet. At the same time, it needed health monitoring that worked both for private resources, which Route 53 cannot probe directly, and for public endpoints. The environment came with the VPC, the web server, the Application Load Balancer, and the CloudWatch alarm already in place, so my work focused on Route 53 and on testing.

| Parameter | Value |
|---|---|
| AWS Region | Not stated in the lab guide (I used the `AWSRegion` value provided by the lab) |
| Associated VPC | `Lab VPC` |
| Hosted zone | `anycompany.internal` (private), with the description "Private zone for internal resources" |
| Web server record | `www`, A type, TTL 300, pointing to the server's private IP |
| Load balancer record | `alb`, A type with an alias to the `BirdWatchers-ALB` ALB, simple routing |
| Evaluate target health | Yes, on the alias record |
| Private health check | `WebServer-Private-Health-Check`, based on a CloudWatch alarm |
| CloudWatch alarm | Monitors the web server CPU, with a 60% threshold (see the notes on the alarm name) |
| Status on INSUFFICIENT state | Use the last known status |
| Public health check | `ALB-Health-Check`, Endpoint type, by domain name, HTTP protocol |
| Test tools | `ping`, `nc`, `curl`, `nslookup`, and `dig`, run from the CommandHost session |
| IP addresses | Provided by the lab (`WebServerPrivateIP` and `WebServerPublicIP`), so I do not reproduce them |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    NAV["🌍 Browser on the Internet"] -.->|"cannot resolve private names"| PHZ
    NAV -->|"public ALB DNS name"| ALB

    subgraph VPC["☁️ Lab VPC"]
        CMD["💻 CommandHost<br/>ping, nc, curl, nslookup, dig"]
        PHZ["🧭 Route 53<br/>Private hosted zone<br/>anycompany.internal"]
        WWW["📝 A record: www<br/>TTL 300 → private IP"]
        ALIAS["📝 Alias record: alb<br/>Simple routing<br/>Evaluate target health: Yes"]
        WEB["🖥️ EC2 web server"]
        ALB["⚖️ BirdWatchers-ALB"]
        BACK["🖥️ Back-end servers<br/>private subnets"]

        CMD -->|"DNS query"| PHZ
        PHZ --> WWW --> WEB
        PHZ --> ALIAS --> ALB --> BACK
    end

    CW["📈 CloudWatch<br/>CPU alarm > 60%"] --> HC1["❤️ WebServer-Private-Health-Check"]
    HC1 -.->|"monitors"| WEB
    R53["🌐 Route 53<br/>global health checkers"] --> HC2["❤️ ALB-Health-Check<br/>HTTP endpoint"]
    HC2 -.->|"probes"| ALB
```

I structured the diagram by separating what happens inside and outside the VPC. Inside it, the CommandHost session queries the `anycompany.internal` private hosted zone, which resolves `www` to the web server's private IP and `alb` to the Application Load Balancer through an alias record. Outside it, a regular browser can only reach the balancer through the public DNS name that AWS provides, because public resolvers cannot see the private zone. For monitoring, the private health check reads the state of a CloudWatch CPU alarm, since Route 53 cannot probe private IPs, while the public health check uses Route 53's global checkers to query the ALB endpoint.

---

## ✅ Prerequisites

- 💻 A computer running Windows, macOS, or Linux and a modern browser such as Chrome or Firefox.
- 🧠 Basic networking and DNS concepts.
- ☁️ Familiarity with Amazon VPC and Amazon EC2.
- ⌨️ Basic comfort with the terminal and the command line.
- 🔓 A browser without pop-up or script blockers that could prevent the lab from starting.

---

## 📊 Results

### 📸 Figure 1 – Web server responding on the lab URL

In this step, I opened the web server's HTTP URL provided by the lab in the browser and confirmed it was serving content, which gave me the baseline to compare against DNS-based access later.

<div align="center"><img src="docs/images/WebServerHTTPUrl_result_pt1.png" alt="Nature's Rainbow: A Symphony of Colors page showing seven colorful birds on a branch" width="800" /></div>

*Figure 1: Page served by the web server showing seven colorful birds on a branch, under the title "Nature's Rainbow: A Symphony of Colors".*

### 📸 Figure 2 – Second page served during the web access tests

During the web access tests, I also captured a second page, different from the first, which shows that more than one piece of content was being delivered in the environment.

<div align="center"><img src="docs/images/WebServerHTTPUrl_result_pt2.png" alt="Friends in the Rain page showing five small birds on a branch in the rain" width="800" /></div>

*Figure 2: Page showing five small birds on a branch in the rain, titled "Friends in the Rain".*

### 💻 Commands run in the CommandHost session

I grouped all the commands I ran in the CommandHost session into three files, stored in the lab's `docs/code` folder:

| File | Related step | Link |
|---|---|---|
| Part 1 | Web server connectivity and HTTP service test (`ping`, `nc`, and `curl`) | [CommandHostSessionURL_pt1.txt](docs/code/CommandHostSessionURL_pt1.txt) |
| Part 2 | `www` record resolution test (`nslookup`, `dig`, and `curl`) | [CommandHostSessionURL_pt2.txt](docs/code/CommandHostSessionURL_pt2.txt) |
| Part 3 | `alb` record resolution test (`nslookup` and `curl`) | [CommandHostSessionURL_pt3.txt](docs/code/CommandHostSessionURL_pt3.txt) |

### 🧪 Tests and actions performed

| Test / Action Performed | Observed Result | Status |
|---|---|---|
| Created the `anycompany.internal` private hosted zone and associated it with `Lab VPC` | The zone came up with the default NS and SOA records | ✅ |
| Tested internal connectivity with `ping` to the server's private IP (part 1) | The server answered inside the VPC, as the lab expects | ✅ |
| Checked port 80 on the public IP with `nc` (part 1) | The port accepted the TCP connection | ✅ |
| Queried the HTTP headers of the public IP with `curl` (part 1) | The server answered successfully, per the lab guide | ✅ |
| Opened the web server's HTTP URL in the browser | The page loaded with the site content (Figures 1 and 2) | ✅ |
| Created the `www` A record with the server's private IP and TTL 300 | The record was registered in the private zone | ✅ |
| Resolved `www.anycompany.internal` with `nslookup`, `dig`, and `curl` on CommandHost (part 2) | The name resolved to the server's private IP and HTTP answered successfully | ✅ |
| Opened `www.anycompany.internal` in the browser | The page did not load and the browser reported the name could not be resolved, as expected for a private zone | ✅ |
| Created the `WebServer-Private-Health-Check` health check from the CloudWatch CPU alarm | The health check was created and started tracking the alarm | ✅ |
| Explored the Metrics, Alarms, Health checkers, and Tags tabs of the health check | I could see the status, the graphs, and the list of global checkers | ✅ |
| Created the `alb` alias record for `BirdWatchers-ALB`, with simple routing and health evaluation on | The record became available in the private zone | ✅ |
| Created the `ALB-Health-Check` health check as an HTTP Endpoint, by domain name | Route 53 started probing the endpoint from several locations | ✅ |
| Resolved `alb.anycompany.internal` with `nslookup` and `curl` on CommandHost (part 3) | The name resolved to the ALB addresses and HTTP answered successfully | ✅ |
| Opened the ALB's public DNS name in the browser and refreshed several times | The content alternated between different pages, showing balancing across the back-end servers | ✅ |
| Opened `alb.anycompany.internal` in the browser | The page did not load, because the browser cannot see the private zone | ✅ |

> 📷 *[Image pending: Please send the screenshot of the `anycompany.internal` private hosted zone with the `www` and `alb` records for update]*

> 📷 *[Image pending: Please send the screenshot of the `WebServer-Private-Health-Check` and `ALB-Health-Check` status for update]*

> 📷 *[Image pending: Please send the screenshot of the access through the ALB's public DNS name for update]*

---

## 🔍 Validation

| Status | Item Tested | Observed Result |
|---|---|---|
| ✅ | Private hosted zone | `anycompany.internal` created and associated with `Lab VPC` |
| ✅ | Web server connectivity | Answers over the internal network (private IP) and on port 80 (public IP) |
| ✅ | Web server HTTP service | Content delivered on the lab URL (Figures 1 and 2) |
| ✅ | Internal resolution of the `www` record | Correct resolution to the private IP inside the VPC |
| ✅ | Private DNS isolation | A browser outside the VPC resolved neither `www` nor `alb` |
| ✅ | Private resource health check | Created from the CloudWatch alarm and monitored in the console |
| ✅ | Public endpoint health check | `ALB-Health-Check` probing the ALB through the global checkers |
| ✅ | Alias record and load balancing | `alb` resolved to the ALB and public access alternated between back-ends |

---

## 💡 Key Takeaways

- 🔒 **I learned in practice that** a private hosted zone only answers inside the VPCs associated with it, which explains why a browser outside the VPC did not resolve the `www` and `alb` names.
- 🧭 **I understood the importance of** using custom internal names, such as `anycompany.internal`, to get service discovery without buying a public domain.
- 🛠️ **I understood that** each tool has its role in diagnostics: `nslookup` for a quick check, `dig` for the detail of the DNS response, and `curl` to validate the application's response.
- ❤️‍🩹 **I analyzed the impact of** picking the right health check type: the standard Route 53 one only probes public endpoints, while the CloudWatch alarm-based one lets me track private resources without exposing them.
- 🔗 **I realized that** an alias record points straight at AWS resources, follows IP changes automatically, and can evaluate target health, which a plain CNAME cannot do.
- ⏱️ **I saw the effect of** TTL in practice: low values propagate changes faster but increase query volume, so it makes sense to use them in tests and raise the value in production.
- 🧠 **Relevance for the exam:** SAA-C03 tests the difference between public and private hosted zones, the use of alias records for ALBs and other AWS resources, the Route 53 health check types (endpoint, CloudWatch alarm, and calculated health checks), and choosing the right routing policy for availability and resilience.

---

## ☁️ AWS Services Covered

![Route 53](https://img.shields.io/badge/Amazon%20Route%2053-8C4FFF?style=flat-square&logo=amazonroute53&logoColor=white) ![ELB](https://img.shields.io/badge/Elastic%20Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![VPC](https://img.shields.io/badge/Amazon%20VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon%20EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)

| Service | Role in the Lab |
|---|---|
| Amazon Route 53 | Hosted the `anycompany.internal` private zone, the A and alias records, and the health checks |
| Elastic Load Balancing (ALB) | Received the traffic from the alias record and distributed requests across the back-end servers |
| Amazon VPC | Provided the `Lab VPC` network, associated with the private hosted zone |
| Amazon CloudWatch | Provided the CPU alarm that fed the private resource health check |
| Amazon EC2 | Ran the web server that I tested |

---

## 👤 Author

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Optional lab completed on the AWS Skill Builder platform 🚀</p>
