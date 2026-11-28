<div align="center">

# ☁️ AWS SA Associate Labs

<img src="docs/images/cover-main.png" alt="AWS SA Associate Labs repository cover" width="100%" />

**Hands-on labs for the AWS Certified Solutions Architect – Associate (SAA-C03) certification**

[Português](README.md) | **English**

![Theme](https://img.shields.io/badge/Theme-AWS%20Solutions%20Architect%20Associate-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-In%20Progress-FF9900?style=flat-square) ![Labs](https://img.shields.io/badge/Labs-23%20total-232F3E?style=flat-square)

![Goal](https://img.shields.io/badge/Goal-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Escola da Nuvem](https://img.shields.io/badge/Escola%20da%20Nuvem-Turma%20C10%20OUT%20--%20DPCN%2019-0A66C2?style=flat-square) ![AWS Skill Builder](https://img.shields.io/badge/Platform-AWS%20Skill%20Builder-FF9900?style=flat-square&logo=amazonaws&logoColor=white) ![Language](https://img.shields.io/badge/Language-English-2E7D32?style=flat-square)

</div>

---

## 📑 Table of Contents

- [📖 About This Repository](#-about-this-repository)
- [🎯 Goals](#-goals)
- [🗂️ Repository Structure](#️-repository-structure)
- [🧭 Lab Tracks](#-lab-tracks)
- [🧠 Exam Domains Covered](#-exam-domains-covered)
- [☁️ AWS Services Covered](#️-aws-services-covered)
- [🔐 Security and Best Practices](#-security-and-best-practices)
- [🎓 About the Programs](#-about-the-programs)
- [👤 Author](#-author)

---

## 📖 About This Repository

This repository holds all the hands-on labs I completed while preparing for the **AWS Certified Solutions Architect – Associate (SAA-C03)** certification. I completed the mandatory labs as part of the **Escola da Nuvem** training program (Class C10 OUT – DPCN 19), and I did the optional labs independently on the **AWS Skill Builder** platform.

I documented every exercise in the first person, focusing on architecture decisions, services involved, and the key takeaways from each session. The goal is not to reproduce step-by-step guides, but to record the reasoning behind design choices and the insights that really stuck with me throughout the journey.

> 💡 *Practicing in real environments, making mistakes and fixing them — that is what turns theory into applicable knowledge. Each lab here was a concrete step in building my Solutions Architect skill set.*

---

## 🎯 Goals

- 🛠️ **Practice** AWS services in real environments with scenarios close to what the SAA-C03 exam tests
- 📝 **Document** each lab clearly, capturing architecture, services, and learning outcomes
- 🧩 **Consolidate** the four exam domains through progressive hands-on exercises
- 🏆 **Prepare** my candidacy for the AWS Certified Solutions Architect – Associate certification

---

## 🗂️ Repository Structure

```
aws-sa-associate-labs/
├── README.md                        ← Main index (PT-BR)
├── README.en.md                     ← Main index (EN)
│
├── Mandatory Labs/                  ← 8 mandatory labs (Escola da Nuvem)
│   ├── README.md
│   ├── README.en.md
│   ├── Lab 01 - Criando um Orcamento na AWS com Budget/
│   ├── Lab 02 - Laboratorio AWS Security Token Service (STS)/
│   ├── Lab 03 - Amazon S3 Basico, Avancado e Acesso a Logs/
│   ├── Lab 04 - Sistema de Arquivos Compartilhado com Amazon EFS e FileGator/
│   ├── Lab 05 - Auto Scaling e Elastic Load Balancer/
│   ├── Lab 06 - Notificações de UploadExclusão no S3 com SNS e SQS/
│   ├── Lab 07 - Monitoramento com CloudWatch/
│   └── Lab 08 - Jogo da Memória/
│
└── Optional Labs/                   ← 15 optional labs (AWS Skill Builder)
    ├── README.md
    ├── README.en.md
    ├── Lab 01 - Introduction to AWS IAM/
    ├── Lab 02 - Configuring Network ACLs and Security Groups in Amazon VPC/
    ├── Lab 03 - Building a Serverless Architecture with SNS, SQS, and Lambda/
    ├── Lab 04 - Event-Driven Architecture with API Gateway, EventBridge, and Lambda/
    ├── Lab 05 - Building an AWS Multi-Tier Architecture/
    ├── Lab 06 - Working with Amazon Elastic Container Service/
    ├── Lab 07 - Building with Amazon RDS Databases/
    ├── Lab 08 - Working with Amazon Redshift/
    ├── Lab 09 - Launching and Managing a Web Application with AWS CloudFormation/
    ├── Lab 10 - Serverless DDB Kinesis Lambda/
    ├── Lab 11 - Building Highly Available Web Application/
    ├── Lab 12 - Implement Custom Authentication with Amazon Cognito/
    ├── Lab 13 - Troubleshooting Website Reachability behind a Load Balancer/
    ├── Lab 14 - Evolution of a website_ Going from single server to serverless/
    └── Lab 15 - Configure DNS and Routing Policies with Amazon Route 53/
```

---

## 🧭 Lab Tracks

| Track | Source | No. of Labs | Focus | Access |
|-------|--------|-------------|-------|--------|
| Mandatory Labs | Escola da Nuvem – Class C10 OUT – DPCN 19 | 8 | Fundamentals, security, storage, compute, messaging, monitoring, and serverless | [📂 View track](Mandatory%20Labs/README.en.md) |
| Optional Labs | AWS Skill Builder | 15 | IAM, VPC, serverless, containers, databases, high availability, DNS, IaC, and troubleshooting | [📂 View track](Optional%20Labs/README.en.md) |

---

## 🧠 Exam Domains Covered

| SAA-C03 Domain | Related Labs |
|----------------|-------------|
| **Domain 1 – Design Secure Architectures** | Mandatory Lab 02 (STS), Mandatory Lab 04 (EFS + IAM), Optional Lab 01 (IAM), Optional Lab 02 (VPC + NACLs), Optional Lab 07 (RDS + Secrets Manager), Optional Lab 12 (Cognito) |
| **Domain 2 – Design Resilient Architectures** | Mandatory Lab 05 (Auto Scaling + ELB), Optional Lab 05 (Multi-Tier), Optional Lab 09 (CloudFormation + ASG), Optional Lab 11 (HA WordPress + FIS), Optional Lab 13 (ALB Troubleshooting), Optional Lab 15 (Route 53) |
| **Domain 3 – Design High-Performing Architectures** | Mandatory Lab 06 (SNS + SQS Fan-out), Mandatory Lab 08 (Serverless), Optional Lab 03 (SNS + SQS + Lambda), Optional Lab 04 (EventBridge + API Gateway), Optional Lab 06 (ECS), Optional Lab 08 (Redshift), Optional Lab 10 (Kinesis + DynamoDB) |
| **Domain 4 – Design Cost-Optimized Architectures** | Mandatory Lab 01 (AWS Budgets), Mandatory Lab 03 (S3 Lifecycle), Optional Lab 14 (Static → Serverless evolution) |

---

## ☁️ AWS Services Covered

![AWS Budgets](https://img.shields.io/badge/AWS-Budgets-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white)
![AWS STS](https://img.shields.io/badge/AWS-STS-DD344C?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white)
![S3 Glacier](https://img.shields.io/badge/S3-Glacier-569A31?style=flat-square&logo=amazons3&logoColor=white)
![Amazon EFS](https://img.shields.io/badge/Amazon-EFS-569A31?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)
![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white)
![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white)
![Amazon SQS](https://img.shields.io/badge/Amazon-SQS-E7157B?style=flat-square&logo=amazonsqs&logoColor=white)
![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white)
![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white)
![Amazon API Gateway](https://img.shields.io/badge/Amazon-API%20Gateway-E7157B?style=flat-square&logo=amazonapigateway&logoColor=white)
![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white)
![Amazon VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon EventBridge](https://img.shields.io/badge/Amazon-EventBridge-E7157B?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon Aurora](https://img.shields.io/badge/Amazon-Aurora-3B48CC?style=flat-square&logo=amazonrds&logoColor=white)
![Amazon RDS](https://img.shields.io/badge/Amazon-RDS-3B48CC?style=flat-square&logo=amazonrds&logoColor=white)
![Amazon ECS](https://img.shields.io/badge/Amazon-ECS-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon Redshift](https://img.shields.io/badge/Amazon-Redshift-8C4FFF?style=flat-square&logo=amazonredshift&logoColor=white)
![AWS CloudFormation](https://img.shields.io/badge/AWS-CloudFormation-E7157B?style=flat-square&logo=awscloudformation&logoColor=white)
![Amazon Kinesis](https://img.shields.io/badge/Amazon-Kinesis-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon ElastiCache](https://img.shields.io/badge/Amazon-ElastiCache-3B48CC?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon Cognito](https://img.shields.io/badge/Amazon-Cognito-DD344C?style=flat-square&logo=amazoncognito&logoColor=white)
![Amazon Route 53](https://img.shields.io/badge/Amazon-Route%2053-8C4FFF?style=flat-square&logo=amazonroute53&logoColor=white)
![AWS Systems Manager](https://img.shields.io/badge/AWS-Systems%20Manager-232F3E?style=flat-square&logo=amazonaws&logoColor=white)
![AWS Secrets Manager](https://img.shields.io/badge/AWS-Secrets%20Manager-DD344C?style=flat-square&logo=amazonaws&logoColor=white)
![AWS FIS](https://img.shields.io/badge/AWS-FIS-E7157B?style=flat-square&logo=amazonaws&logoColor=white)
![AWS CloudShell](https://img.shields.io/badge/AWS-CloudShell-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

| Service | Where I practiced it |
|---------|----------------------|
| AWS Budgets | Mandatory Lab 01 |
| AWS IAM | Mandatory Labs 02, 04; Optional Labs 01, 07, 09 |
| AWS STS | Mandatory Lab 02 |
| Amazon S3 | Mandatory Labs 03, 06, 08; Optional Labs 03, 09, 14 |
| S3 Glacier Instant Retrieval | Mandatory Lab 03 |
| Amazon EFS | Mandatory Lab 04; Optional Labs 05, 11 |
| Amazon EC2 | Mandatory Labs 04, 05, 07; Optional Labs 02, 05, 06, 09, 11, 13, 14 |
| EC2 Auto Scaling | Mandatory Lab 05; Optional Labs 05, 09, 11 |
| Elastic Load Balancing (ALB/NLB) | Mandatory Lab 05; Optional Labs 05, 06, 09, 11, 13, 15 |
| Amazon SNS | Mandatory Labs 01, 06, 07; Optional Lab 03 |
| Amazon SQS | Mandatory Lab 06; Optional Lab 03 |
| Amazon CloudWatch | Mandatory Lab 07; Optional Labs 08, 10, 12, 15 |
| AWS Lambda | Mandatory Lab 08; Optional Labs 03, 04, 07, 10, 12 |
| Amazon API Gateway | Mandatory Lab 08; Optional Lab 04 |
| Amazon DynamoDB | Mandatory Lab 08; Optional Labs 04, 10, 14 |
| Amazon VPC | Optional Labs 02, 05, 11, 13, 15 |
| Amazon EventBridge | Optional Lab 04 |
| Amazon Aurora | Optional Labs 05, 11 |
| Amazon RDS (MySQL) | Optional Lab 07 |
| Amazon ECS | Optional Lab 06 |
| Amazon Redshift | Optional Lab 08 |
| AWS CloudFormation | Optional Labs 05, 09, 11 |
| Amazon Kinesis | Optional Lab 10 |
| Amazon ElastiCache (Memcached) | Optional Lab 11 |
| Amazon Cognito | Optional Lab 12 |
| Amazon Route 53 | Optional Lab 15 |
| AWS Systems Manager | Mandatory Labs 02, 04; Optional Labs 07, 14 |
| AWS Secrets Manager | Optional Lab 07 |
| AWS FIS | Optional Lab 11 |
| AWS CloudShell | Mandatory Lab 02 |

---

## 🔐 Security and Best Practices

> ⚠️ **Note:** All evidence in this repository was produced in training environments with IAM permissions scoped to each lab. Any 12-digit AWS account IDs that appear in console screenshots are masked as `XXXX-XXXX-XXXX`. No real access keys, passwords, or tokens are exposed in this repository.

---

## 🎓 About the Programs

**Escola da Nuvem** is an online distance-learning (EAD) institution focused on cloud training programs, primarily in partnership with Amazon Web Services (AWS). I participated in Class C10 OUT – DPCN 19, which covered the AWS Certified Solutions Architect – Associate curriculum through live sessions, learning materials, and the hands-on labs that make up the Mandatory track in this repository.

**AWS Skill Builder** is Amazon Web Services' official learning platform, offering courses, guided labs, and certification practice exams. The 15 labs in the Optional track were completed independently on this platform, extending coverage of the SAA-C03 domains beyond the mandatory program content.

---

## 👤 Author

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-lucaspimentabarretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto)
[![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Study repository for the AWS Certified Solutions Architect – Associate (SAA-C03) certification 🚀</p>
