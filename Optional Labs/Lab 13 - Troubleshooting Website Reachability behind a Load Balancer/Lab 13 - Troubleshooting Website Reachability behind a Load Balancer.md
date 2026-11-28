<div align="center">

<h1>🌐 Troubleshooting Website Reachability behind a Load Balancer</h1>

**Hands-on lab: diagnosing and fixing an Application Load Balancer with an unreachable website and a single point of failure**

![ELB](https://img.shields.io/badge/Elastic%20Load%20Balancing-ALB-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Theme](https://img.shields.io/badge/Theme-Networking%20%26%20High%20Availability-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Completed-2E7D32?style=flat-square)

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

In this lab, I stepped into the role of someone handling a classic support ticket: a website hosted on two EC2 instances, protected in private subnets behind an Application Load Balancer, simply would not respond from the Internet. My job was to investigate the environment that was already provisioned, find every misconfiguration, and fix them without creating any new resources, working only with what was already there.

Once access was restored, I moved on to the second part of the challenge: proving that the solution could survive the loss of one instance. I deliberately stopped one of the servers, observed the behavior, and adjusted the architecture until the site stayed online with only one instance running.

> 💬 *Troubleshooting a load-balanced environment is a layer-by-layer sweep: listener, security group, target group, and health checks must all line up, and a single misplaced piece takes the whole path down.*

---

## 🎯 Objectives

1. 🔎 Examine the current configuration of the Application Load Balancer and the EC2 instances hosting the website.
2. 🛠️ Identify the misconfigurations preventing access to the site through the load balancer DNS name.
3. 🔌 Fix the listener port so it matched the port the HTTP service listens on.
4. 🔐 Adjust the servers' security group inbound rules following the principle of least privilege.
5. ♻️ Eliminate the single point of failure and validate high availability by simulating an instance outage.
6. ✔️ Confirm load balancing across both instances through the target group health checks.

---

## 🧩 Scenario

The environment came pre-built, with a VPC containing two public and two private subnets spread across two Availability Zones. The ALB sat in the public subnets and the web servers in the private ones. The route tables, Internet Gateway, and NAT Gateway were correct, so the problem was concentrated in the load balancer, security, and target layers. I also started from the premise given by the lab that the HTTP service and the website files were healthy and listening on TCP port 80.

| Parameter | Value |
|---|---|
| AWS Region | Not stated in the lab guide (I kept the lab's default Region) |
| VPC | `Lab-VPC` |
| Public subnets | `Public-Subnet-1` and `Public-Subnet-2` |
| Private subnets | `Private-Subnet-1` and `Private-Subnet-2` |
| CIDR blocks | Not provided in the lab guide |
| Gateways | 1 Internet Gateway and 1 NAT Gateway (in `Public-Subnet-1`) |
| Load balancer | Application Load Balancer `Lab-lb`, internet-facing |
| EC2 instances | `WebServer-1` and `WebServer-2`, one in each private subnet |
| Target group | `Lab-WebServer-TargetGroup` |
| ALB security group | `ALB-SG` |
| Server security group | `WebServer-SG` |
| Web service port | HTTP, TCP 80 |
| Listener before the fix | HTTP:8080 (incorrect) |
| Listener after the fix | HTTP:80 |
| Estimated duration | About 60 minutes |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    U["👤 User"] --> I["🌍 Internet"]
    I --> IGW["🚪 Internet Gateway"]
    IGW --> ALB["⚖️ Application Load Balancer<br/>Lab-lb<br/>Listener HTTP:80"]

    subgraph VPC["☁️ Lab-VPC"]
        subgraph AZ1["📍 Availability Zone 1"]
            PUB1["🟢 Public-Subnet-1<br/>ALB ENI + NAT GW"]
            PRIV1["🔒 Private-Subnet-1<br/>🖥️ WebServer-1"]
        end
        subgraph AZ2["📍 Availability Zone 2"]
            PUB2["🟢 Public-Subnet-2<br/>ALB ENI"]
            PRIV2["🔒 Private-Subnet-2<br/>🖥️ WebServer-2"]
        end
    end

    ALB --> PUB1
    ALB --> PUB2
    PUB1 -->|"HTTP 80 (ALB-SG → WebServer-SG)"| PRIV1
    PUB2 -->|"HTTP 80 (ALB-SG → WebServer-SG)"| PRIV2
    TG["🎯 Lab-WebServer-TargetGroup<br/>Health checks"] -.-> PRIV1
    TG -.-> PRIV2
```

I structured the flow by following the path of a single request: the user reaches the Internet Gateway, which hands the traffic to the ALB. The listener accepts the connection on port 80, and the ALB, through its network interfaces in the two public subnets, forwards the request to the instances registered in the target group, which stay isolated in the private subnets. The servers only accept HTTP traffic coming from the `ALB-SG` security group rather than from anywhere, which keeps exposure to a minimum. The target group monitors each instance's health and only sends traffic to healthy ones, and that is what delivers high availability across the two Availability Zones.

---

## ✅ Prerequisites

- 🧠 Basic navigation of the AWS Management Console.
- ⚖️ Familiarity with Elastic Load Balancing (listeners, rules, and target groups).
- 🌐 Basic knowledge of Amazon VPC (subnets, routes, and security groups).
- 🖥️ Familiarity with Amazon EC2.
- 🔓 A browser without pop-up or script blockers that could prevent the lab from starting.

---

## 📊 Results

Since this lab does not use screenshots, I recorded below each test and action I performed, along with what I observed at every step.

| Test / Action Performed | Observed Result | Status |
|---|---|---|
| Opened the ALB DNS name in the browser before any fix | The page did not load and the browser reported a connection failure, confirming the problem | ✅ |
| Inspected the `Lab-lb` listener | Found the listener on HTTP:8080 while the servers answered on port 80 | ✅ |
| Changed the listener from HTTP:8080 to HTTP:80 | The console confirmed the change was saved successfully | ✅ |
| Reviewed the `ALB-SG` rules | Inbound allowed HTTP 80 from anywhere and outbound allowed HTTP to `WebServer-SG`, with no apparent faults | ✅ |
| Reviewed the `WebServer-SG` rules | There were no inbound rules at all; the outbound rules were appropriate | ✅ |
| Confirmed both instances share the same `WebServer-SG` | `WebServer-1` and `WebServer-2` used the same group, so one fix would cover both | ✅ |
| Added an inbound HTTP (port 80) rule with `ALB-SG` as the source | The console confirmed the inbound rules were updated | ✅ |
| Opened the ALB DNS name again | The site loaded showing the name and ID of `WebServer-1` (after 1 to 2 minutes for the instance to become healthy) | ✅ |
| Stopped `WebServer-1` and opened the ALB DNS name | The site became unreachable, exposing the single point of failure | ✅ |
| Made sure `WebServer-1` and `WebServer-2` were both registered in `Lab-WebServer-TargetGroup` | The target group now had both instances, removing the dependency on a single one | ✅ |
| Opened the ALB DNS name with `WebServer-1` still stopped | The site loaded showing the name and ID of `WebServer-2` | ✅ |
| Started `WebServer-1` and checked the Targets tab of the target group | Both instances showed as Healthy | ✅ |
| Refreshed the page several times in the browser | The content alternated between `WebServer-1` and `WebServer-2`, confirming load balancing | ✅ |

---

## 🔍 Validation

| Status | Item Tested | Observed Result |
|---|---|---|
| ✅ | ALB listener port | Fixed to HTTP:80, matching the web service port |
| ✅ | `ALB-SG` rules | Inbound HTTP 80 and outbound HTTP to `WebServer-SG` were already correct |
| ✅ | `WebServer-SG` inbound rules | HTTP 80 allowed only from `ALB-SG` |
| ✅ | Access through the ALB DNS name | Site responding from the Internet after the fixes |
| ✅ | `WebServer-1` outage | Site remained reachable, served by `WebServer-2` |
| ✅ | Target health | Both instances in Healthy state in the target group |
| ✅ | Traffic distribution | Responses alternating between `WebServer-1` and `WebServer-2` |

---

## 💡 Key Takeaways

- 🔌 **I learned in practice that** the listener must use the same port the application listens on; a simple 8080 instead of 80 was enough to take the site down.
- 🔐 **I understood the importance of** referencing a security group as a source instead of opening traffic to the whole Internet, which keeps the instances private and protected.
- 🧭 **I realized that** a security group with no inbound rules blocks all incoming traffic, even when the listener and routes are correct.
- 🪜 **I analyzed the impact of** investigating in layers (listener, security groups, NACLs, route tables, and target group), which avoids wasting time changing the wrong thing.
- ♻️ **I validated that** having instances in more than one Availability Zone only delivers high availability when all of them are registered and healthy in the target group.
- ❤️‍🩹 **I noticed that** target group health checks decide where the ALB sends traffic, and they can take one to two minutes to reflect an instance's real state.
- 🧠 **Relevance for the exam:** SAA-C03 frequently tests ALB troubleshooting scenarios, such as a mismatch between listener and target port, using a security group as a source to isolate private instances, and resilient Multi-AZ design with health checks to eliminate single points of failure.

---

## ☁️ AWS Services Covered

![ELB](https://img.shields.io/badge/Elastic%20Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![VPC](https://img.shields.io/badge/Amazon%20VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon%20EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)

| Service | Role in the Lab |
|---|---|
| Elastic Load Balancing (ALB) | Received Internet traffic through the listener and distributed it across the instances registered in the target group |
| Amazon VPC | Provided the network (public and private subnets, routes, Internet Gateway, and NAT Gateway) and the security groups controlling traffic |
| Amazon EC2 | Hosted the website on the `WebServer-1` and `WebServer-2` instances, in private subnets across two Availability Zones |

---

## 👤 Author

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Optional lab completed on the AWS Skill Builder platform 🚀</p>
