<div align="center">

# 📋 Mandatory Labs

<img src="../docs/images/cover-mandatory.png" alt="Mandatory Labs track cover" width="100%" />

**Mandatory lab track from the Escola da Nuvem training program – Class C10 OUT – DPCN 19**

[Português](README.md) | **English**

![Theme](https://img.shields.io/badge/Theme-Mandatory%20Labs-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Completed-2E7D32?style=flat-square) ![Labs](https://img.shields.io/badge/Labs-8%20labs-232F3E?style=flat-square)

![Goal](https://img.shields.io/badge/Goal-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Escola da Nuvem](https://img.shields.io/badge/Escola%20da%20Nuvem-Turma%20C10%20OUT%20--%20DPCN%2019-0A66C2?style=flat-square) ![Language](https://img.shields.io/badge/Language-English-2E7D32?style=flat-square)

⬅️ [Back to main README](../README.en.md)

</div>

---

## 📑 Table of Contents

- [📖 About This Track](#-about-this-track)
- [🗺️ Lab Overview](#️-lab-overview)
- [🧪 Labs](#-labs)
- [☁️ Services Covered](#️-services-covered)
- [🧭 Navigation](#-navigation)
- [👤 Author](#-author)

---

## 📖 About This Track

The labs in this track are part of the mandatory curriculum I completed in the **Escola da Nuvem** program (Class C10 OUT – DPCN 19). Each exercise was designed to cover hands-on fundamentals for the SAA-C03 exam, ranging from financial governance and identity security to distributed storage, elastic compute, asynchronous messaging, monitoring, and a fully serverless application.

I ran all eight labs in real AWS environments with IAM permissions scoped to each exercise. The progressive sequence was built to accumulate knowledge: what I learned in one lab resurfaced in the next, deepening my understanding with each iteration.

> 💡 *The mandatory labs were the practical foundation of my preparation. Without them, the exam concepts would have stayed theoretical.*

---

## 🗺️ Lab Overview

| Lab | Topic | Services | Access |
|-----|-------|----------|--------|
| Lab 01 | Cost governance with alerts | AWS Budgets, SNS | [📄 PT](Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget/Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget.md) \| [📄 EN](Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget/Lab%2001%20-%20AWS%20Budget%20Creation.md) |
| Lab 02 | Temporary credentials with STS | AWS STS, AWS IAM, CloudShell | [📄 PT](Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29/Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29.md) \| [📄 EN](Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29/Lab%2002%20-%20AWS%20Security%20Token%20Service%20%28STS%29.md) |
| Lab 03 | S3: versioning, lifecycle, and logs | Amazon S3, S3 Glacier | [📄 PT](Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs/Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs.md) \| [📄 EN](Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs/Lab%2003%20-%20Amazon%20S3%20Basic%2C%20Advanced%2C%20and%20Access%20Logs.md) |
| Lab 04 | Shared file system | Amazon EFS, EC2, IAM, SSM | [📄 PT](Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator/Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator.md) \| [📄 EN](Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator/Lab%2004%20-%20Shared%20File%20System%20with%20Amazon%20EFS%20and%20FileGator.md) |
| Lab 05 | Auto Scaling and load balancing | EC2, Auto Scaling, ELB | [📄 PT](Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer/Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer.md) \| [📄 EN](Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer/Lab%2005%20-%20Auto%20Scaling%20and%20Elastic%20Load%20Balancer.md) |
| Lab 06 | S3 event notifications | Amazon S3, SNS, SQS | [📄 PT](Lab%2006%20-%20Notifica%C3%A7%C3%B5es%20de%20UploadExclus%C3%A3o%20no%20S3%20com%20SNS%20e%20SQS/Lab%2006%20-%20Notificacoes%20de%20Upload%20e%20Exclusao%20no%20S3%20com%20SNS%20e%20SQS.md) \| [📄 EN](Lab%2006%20-%20Notifica%C3%A7%C3%B5es%20de%20UploadExclus%C3%A3o%20no%20S3%20com%20SNS%20e%20SQS/Lab%2006%20-%20S3%20Upload%20and%20Delete%20Notifications%20with%20SNS%20and%20SQS.md) |
| Lab 07 | Monitoring and CPU alerts | EC2, CloudWatch, SNS | [📄 PT](Lab%2007%20-%20Monitoramento%20com%20CloudWatch/Lab%2007%20-%20Monitoramento%20com%20CloudWatch.md) \| [📄 EN](Lab%2007%20-%20Monitoramento%20com%20CloudWatch/Lab%2007%20-%20Monitoring%20with%20CloudWatch.md) |
| Lab 08 | Serverless game with API and NoSQL | S3, API Gateway, Lambda, DynamoDB | [📄 PT](Lab%2008%20-%20Jogo%20da%20Mem%C3%B3ria/Lab%2008%20-%20Jogo%20da%20Memoria%20na%20Nuvem.md) \| [📄 EN](Lab%2008%20-%20Jogo%20da%20Mem%C3%B3ria/Lab%2008%20-%20Memory%20Game%20in%20the%20Cloud.md) |

---

## 🧪 Labs

### 🔹 Lab 01 – AWS Budget Creation

I configured a US $10 cost budget in **AWS Budgets** and set up an automatic email alert triggered at 10% of the limit. I validated that the notification arrived in my inbox, putting into practice the principle of proactive financial visibility under the shared responsibility model.

![AWS Budgets](https://img.shields.io/badge/AWS-Budgets-FF9900?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white)

📄 [Português](Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget/Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget.md) | 📄 [English](Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget/Lab%2001%20-%20AWS%20Budget%20Creation.md)

---

### 🔹 Lab 02 – AWS Security Token Service (STS)

I created an IAM role with the `AmazonS3FullAccess` policy, assumed it via the console and through **AWS CloudShell** using Python/Boto3, generated temporary credentials with STS, and simulated session expiration. I learned firsthand how the trust policy controls who can assume the role and why ephemeral credentials reduce exposure risk.

![AWS STS](https://img.shields.io/badge/AWS-STS-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![AWS CloudShell](https://img.shields.io/badge/AWS-CloudShell-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29/Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29.md) | 📄 [English](Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29/Lab%2002%20-%20AWS%20Security%20Token%20Service%20%28STS%29.md)

---

### 🔹 Lab 03 – Amazon S3: Basic, Advanced, and Access Logs

I enabled versioning on an S3 bucket, recovered a previous version of an object, created a lifecycle rule to automatically transition objects to **Glacier Instant Retrieval** after 30 days, and activated server access logging to a dedicated bucket. The exercise solidified how to protect data, automate storage costs, and maintain access traceability.

![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![S3 Glacier](https://img.shields.io/badge/S3-Glacier-569A31?style=flat-square&logo=amazons3&logoColor=white)

📄 [Português](Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs/Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs.md) | 📄 [English](Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs/Lab%2003%20-%20Amazon%20S3%20Basic%2C%20Advanced%2C%20and%20Access%20Logs.md)

---

### 🔹 Lab 04 – Shared File System with Amazon EFS and FileGator

I provisioned two EC2 instances in separate Availability Zones, created an **Amazon EFS** file system, and mounted it via NFSv4 on both machines. I deployed **FileGator** (a PHP/Apache web file manager) as the validation application and confirmed that a file uploaded from one instance was immediately visible on the other, proving data sharing without dependence on the local disk.

![Amazon EFS](https://img.shields.io/badge/Amazon-EFS-569A31?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![AWS Systems Manager](https://img.shields.io/badge/AWS-Systems%20Manager-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator/Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator.md) | 📄 [English](Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator/Lab%2004%20-%20Shared%20File%20System%20with%20Amazon%20EFS%20and%20FileGator.md)

---

### 🔹 Lab 05 – Auto Scaling and Elastic Load Balancer

I configured an **Auto Scaling** group integrated with an **Elastic Load Balancer**, defining scaling policies based on utilization metrics. The lab covered the full elasticity cycle: launch template provisioning, load balancer association, minimum/desired/maximum capacity settings, and traffic balancing validation across instances.

![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer/Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer.md) | 📄 [English](Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer/Lab%2005%20-%20Auto%20Scaling%20and%20Elastic%20Load%20Balancer.md)

---

### 🔹 Lab 06 – S3 Upload and Delete Notifications with SNS and SQS

I built an event pipeline using the **fan-out** pattern: configured an S3 bucket to publish create and delete events to an **SNS** topic, which delivered messages simultaneously to my email (via a confirmed subscription) and to an **SQS** queue with raw message delivery enabled. I adjusted the resource-based access policies on each service and validated the end-to-end flow with a real upload.

![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white) ![Amazon SQS](https://img.shields.io/badge/Amazon-SQS-E7157B?style=flat-square&logo=amazonsqs&logoColor=white)

📄 [Português](Lab%2006%20-%20Notifica%C3%A7%C3%B5es%20de%20UploadExclus%C3%A3o%20no%20S3%20com%20SNS%20e%20SQS/Lab%2006%20-%20Notificacoes%20de%20Upload%20e%20Exclusao%20no%20S3%20com%20SNS%20e%20SQS.md) | 📄 [English](Lab%2006%20-%20Notifica%C3%A7%C3%B5es%20de%20UploadExclus%C3%A3o%20no%20S3%20com%20SNS%20e%20SQS/Lab%2006%20-%20S3%20Upload%20and%20Delete%20Notifications%20with%20SNS%20and%20SQS.md)

---

### 🔹 Lab 07 – Monitoring with CloudWatch

I provisioned an EC2 instance, installed `stress-ng`, and generated controlled CPU load to trigger a **Amazon CloudWatch** alarm. I created an SNS topic, subscribed my email, and linked the topic to the alarm's `ALARM` state action. I watched the state transition in real time and confirmed the alert arrived in my inbox, completing the full observability loop.

![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white)

📄 [Português](Lab%2007%20-%20Monitoramento%20com%20CloudWatch/Lab%2007%20-%20Monitoramento%20com%20CloudWatch.md) | 📄 [English](Lab%2007%20-%20Monitoramento%20com%20CloudWatch/Lab%2007%20-%20Monitoring%20with%20CloudWatch.md)

---

### 🔹 Lab 08 – Memory Game in the Cloud

I deployed a memory game to production on AWS with a fully serverless architecture: I hosted the static frontend on **Amazon S3**, created a **DynamoDB** table to store game results, wrote a **Lambda** function in Python for the business logic, and exposed three REST endpoints via **API Gateway** with CORS enabled. I connected the game to the API through `config.js`, played a match, and validated that the result landed in the table.

![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![Amazon API Gateway](https://img.shields.io/badge/Amazon-API%20Gateway-E7157B?style=flat-square&logo=amazonapigateway&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white)

📄 [Português](Lab%2008%20-%20Jogo%20da%20Mem%C3%B3ria/Lab%2008%20-%20Jogo%20da%20Memoria%20na%20Nuvem.md) | 📄 [English](Lab%2008%20-%20Jogo%20da%20Mem%C3%B3ria/Lab%2008%20-%20Memory%20Game%20in%20the%20Cloud.md)

---

## ☁️ Services Covered

![AWS Budgets](https://img.shields.io/badge/AWS-Budgets-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white)
![AWS STS](https://img.shields.io/badge/AWS-STS-DD344C?style=flat-square&logo=amazonaws&logoColor=white)
![AWS CloudShell](https://img.shields.io/badge/AWS-CloudShell-232F3E?style=flat-square&logo=amazonaws&logoColor=white)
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
![AWS Systems Manager](https://img.shields.io/badge/AWS-Systems%20Manager-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

| Service | Labs where it appears |
|---------|----------------------|
| AWS Budgets | Lab 01 |
| AWS IAM | Labs 02, 04 |
| AWS STS | Lab 02 |
| AWS CloudShell | Lab 02 |
| Amazon S3 | Labs 03, 06, 08 |
| S3 Glacier Instant Retrieval | Lab 03 |
| Amazon EFS | Lab 04 |
| Amazon EC2 | Labs 04, 05, 07 |
| EC2 Auto Scaling | Lab 05 |
| Elastic Load Balancing | Lab 05 |
| Amazon SNS | Labs 01, 06, 07 |
| Amazon SQS | Lab 06 |
| Amazon CloudWatch | Lab 07 |
| AWS Lambda | Lab 08 |
| Amazon API Gateway | Lab 08 |
| Amazon DynamoDB | Lab 08 |
| AWS Systems Manager | Labs 02, 04 |

---

## 🧭 Navigation

- [⬅️ Main README](../README.en.md)
- [➡️ Optional Labs](../Optional%20Labs/README.en.md)

---

## 👤 Author

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-lucaspimentabarretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto)
[![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Labs completed as part of the Escola da Nuvem program, Class C10 OUT – DPCN 19 🚀</p>
