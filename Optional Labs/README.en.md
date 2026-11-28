<div align="center">

# 🧪 Optional Labs

<img src="../docs/images/cover-optional.png" alt="Optional Labs track cover" width="100%" />

**Optional lab track completed on the AWS Skill Builder platform**

[Português](README.md) | **English**

![Theme](https://img.shields.io/badge/Theme-Optional%20Labs-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Completed-2E7D32?style=flat-square) ![Labs](https://img.shields.io/badge/Labs-15%20labs-232F3E?style=flat-square)

![Goal](https://img.shields.io/badge/Goal-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Platform](https://img.shields.io/badge/Platform-AWS%20Skill%20Builder-FF9900?style=flat-square&logo=amazonaws&logoColor=white) ![Language](https://img.shields.io/badge/Language-English-2E7D32?style=flat-square)

⬅️ [Back to main README](../README.en.md)

</div>

---

## 📑 Table of Contents

- [📖 About This Track](#-about-this-track)
- [🗺️ Lab Overview](#️-lab-overview)
- [🧪 Labs](#-labs)
- [🧩 Cross-Cutting Themes](#-cross-cutting-themes)
- [☁️ Services Covered](#️-services-covered)
- [🧭 Navigation](#-navigation)
- [👤 Author](#-author)

---

## 📖 About This Track

The labs in this track are the optional exercises I completed independently on the **AWS Skill Builder** platform, alongside the mandatory curriculum of the Escola da Nuvem program. I selected titles that covered topics not deeply explored in the mandatory labs — such as VPC, containers, relational and non-relational databases, data warehousing, IaC, chaos-proven high availability, and DNS routing.

With 15 labs, this track nearly doubled my hands-on coverage of the SAA-C03 domains and solidified the architecture patterns that appear frequently in exam questions: multi-tier, event-driven, serverless, AZ-failure resilience, and network troubleshooting.

> 💡 *Each optional lab was a deliberate choice to close a specific gap in my knowledge. In the end, the sum of these exercises translated theory into practical architecture.*

---

## 🗺️ Lab Overview

| Lab | Topic | Services | Access |
|-----|-------|----------|--------|
| Lab 01 | Access control with IAM | IAM, EC2, S3 | [📄 PT](Lab%2001%20-%20Introduction%20to%20AWS%20IAM/Lab%2001%20-%20Introducao%20ao%20AWS%20IAM.md) \| [📄 EN](Lab%2001%20-%20Introduction%20to%20AWS%20IAM/Lab%2001%20-%20Introduction%20to%20AWS%20IAM.md) |
| Lab 02 | NACLs and Security Groups in VPC | VPC, EC2, Session Manager | [📄 PT](Lab%2002%20-%20Configuring%20Network%20ACLs%20and%20Security%20Groups%20in%20Amazon%20VPC/Lab%2002%20-%20Configurar%20Network%20Access%20Control%20Lists%20e%20Security%20Groups%20no%20Amazon%20VPC.md) \| [📄 EN](Lab%2002%20-%20Configuring%20Network%20ACLs%20and%20Security%20Groups%20in%20Amazon%20VPC/Lab%2002%20-%20Configure%20Network%20Access%20Control%20Lists%20and%20Security%20Groups%20in%20Amazon%20VPC.md) |
| Lab 03 | Serverless architecture with fan-out | SNS, SQS, Lambda, S3 | [📄 PT](Lab%2003%20-%20Building%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda/Lab%2003%20-%20Construir%20uma%20Arquitetura%20Serverless%20com%20SNS%2C%20SQS%20e%20Lambda.md) \| [📄 EN](Lab%2003%20-%20Building%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda/Lab%2003%20-%20Build%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda.md) |
| Lab 04 | Event-driven architecture | API Gateway, EventBridge, Lambda, DynamoDB | [📄 PT](Lab%2004%20-%20Event-Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%2C%20and%20Lambda/Lab%2004%20-%20Arquitetura%20Orientada%20a%20Eventos%20com%20API%20Gateway%2C%20EventBridge%20e%20Lambda.md) \| [📄 EN](Lab%2004%20-%20Event-Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%2C%20and%20Lambda/Lab%2004%20-%20Event%20Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%20and%20Lambda.md) |
| Lab 05 | Multi-tier architecture on AWS | VPC, Aurora, EFS, ALB, Auto Scaling, CloudFormation | [📄 PT](Lab%2005%20-%20Building%20an%20AWS%20Multi-Tier%20Architecture/Lab%2005%20-%20Crie%20uma%20Arquitetura%20Multicamadas%20na%20AWS.md) \| [📄 EN](Lab%2005%20-%20Building%20an%20AWS%20Multi-Tier%20Architecture/Lab%2005%20-%20Build%20a%20Multi-Tier%20AWS%20Architecture.md) |
| Lab 06 | Containers with Amazon ECS | ECS, EC2, NLB | [📄 PT](Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service/Lab%2006%20-%20Trabalhando%20com%20o%20Amazon%20Elastic%20Container%20Service.md) \| [📄 EN](Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service/Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service.md) |
| Lab 07 | Highly available RDS database | RDS MySQL, Secrets Manager, EC2, Lambda | [📄 PT](Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases/Lab%2007%20-%20Construindo%20com%20Bancos%20de%20Dados%20Amazon%20RDS.md) \| [📄 EN](Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases/Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases.md) |
| Lab 08 | Data warehouse with Amazon Redshift | Redshift, S3, IAM, CloudWatch | [📄 PT](Lab%2008%20-%20Working%20with%20Amazon%20Redshift/Lab%2008%20-%20Trabalhando%20com%20Amazon%20Redshift.md) \| [📄 EN](Lab%2008%20-%20Working%20with%20Amazon%20Redshift/Lab%2008%20-%20Working%20with%20Amazon%20Redshift.md) |
| Lab 09 | Infrastructure as code with CloudFormation | CloudFormation, S3, EC2, Auto Scaling, ELB | [📄 PT](Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation/Lab%2009%20-%20Provisionamento%20e%20Gerenciamento%20de%20Aplicacao%20Web%20com%20AWS%20CloudFormation.md) \| [📄 EN](Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation/Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation.md) |
| Lab 10 | Serverless architectures with Kinesis and DynamoDB | Lambda, Kinesis, DynamoDB, CloudWatch | [📄 PT](Lab%2010%20-%20Serverless%20DDB%20Kinesis%20Lambda/Lab%2010%20-%20Arquiteturas%20Serverless%20com%20Amazon%20DynamoDB%20e%20Amazon%20Kinesis%20Streams%20com%20AWS%20Lambda.md) \| [📄 EN](Lab%2010%20-%20Serverless%20DDB%20Kinesis%20Lambda/Lab%2010%20-%20Serverless%20Architectures%20with%20Amazon%20DynamoDB%20and%20Amazon%20Kinesis%20Streams%20with%20AWS%20Lambda.md) |
| Lab 11 | Highly available WordPress application | CloudFormation, Aurora, ElastiCache, EFS, ALB, Auto Scaling, FIS | [📄 PT](Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application/Lab%2011%20-%20Aplicacao%20Web%20Altamente%20Disponivel.md) \| [📄 EN](Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application/Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application.md) |
| Lab 12 | Custom authentication with Cognito | Cognito, Lambda, CloudWatch, IAM | [📄 PT](Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito/Lab%2012%20-%20Autenticacao%20Personalizada%20com%20Amazon%20Cognito.md) \| [📄 EN](Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito/Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito.md) |
| Lab 13 | ALB troubleshooting and high availability | ALB, VPC, EC2 | [📄 PT](Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer/Lab%2013%20-%20Solucao%20de%20Problemas%20de%20Acessibilidade%20de%20Site%20atras%20de%20um%20Load%20Balancer.md) \| [📄 EN](Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer/Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer.md) |
| Lab 14 | Website evolution: static → serverless | S3, EC2, DynamoDB | [📄 PT](Lab%2014%20-%20Evolution%20of%20a%20website_%20Going%20from%20single%20server%20to%20serverless/Lab%2014%20-%20Evolucao%20de%20um%20Site%20-%20Do%20Servidor%20Unico%20ao%20Serverless.md) \| [📄 EN](Lab%2014%20-%20Evolution%20of%20a%20website_%20Going%20from%20single%20server%20to%20serverless/Lab%2014%20-%20Evolution%20of%20a%20Website%20-%20From%20Single%20Server%20to%20Serverless.md) |
| Lab 15 | DNS and routing policies with Route 53 | Route 53, ALB, CloudWatch, EC2 | [📄 PT](Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053/Lab%2015%20-%20Configuracao%20de%20DNS%20e%20Politicas%20de%20Roteamento%20com%20Amazon%20Route%2053.md) \| [📄 EN](Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053/Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053.md) |

---

## 🧪 Labs

### 🔹 Lab 01 – Introduction to AWS IAM

I explored pre-created IAM users, groups, and policies in a real business scenario: I assigned three users to their correct groups (`S3-Support`, `EC2-Support`, and `EC2-Admin`), inspected the managed and inline policies on each group, and validated the access boundaries across **Amazon EC2** and **Amazon S3**. I learned firsthand how the least-privilege principle translates into RBAC configuration in the console.

![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white)

📄 [Português](Lab%2001%20-%20Introduction%20to%20AWS%20IAM/Lab%2001%20-%20Introducao%20ao%20AWS%20IAM.md) | 📄 [English](Lab%2001%20-%20Introduction%20to%20AWS%20IAM/Lab%2001%20-%20Introduction%20to%20AWS%20IAM.md)

---

### 🔹 Lab 02 – Configure Network ACLs and Security Groups in Amazon VPC

I implemented defense in depth for VPC networking: I built two **Network ACLs** from scratch, attached each to a different public subnet, and defined inbound and outbound rules. I tuned **Security Group** inbound rules on two EC2 instances (HTTP, HTTPS, and ICMP) and used `ping` via **Session Manager** to diagnose and fix a connectivity problem caused by a missing NACL inbound rule.

![Amazon VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS Systems Manager](https://img.shields.io/badge/AWS-Systems%20Manager-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2002%20-%20Configuring%20Network%20ACLs%20and%20Security%20Groups%20in%20Amazon%20VPC/Lab%2002%20-%20Configurar%20Network%20Access%20Control%20Lists%20e%20Security%20Groups%20no%20Amazon%20VPC.md) | 📄 [English](Lab%2002%20-%20Configuring%20Network%20ACLs%20and%20Security%20Groups%20in%20Amazon%20VPC/Lab%2002%20-%20Configure%20Network%20Access%20Control%20Lists%20and%20Security%20Groups%20in%20Amazon%20VPC.md)

---

### 🔹 Lab 03 – Build a Serverless Architecture with SNS, SQS, and Lambda

I architected and deployed a serverless image-processing pipeline using the **fan-out** pattern: configured S3 event notifications to publish to an **SNS** topic, which broadcast messages to three independent **SQS** queues, each triggering a separate **Lambda** function to generate resized image variants (thumbnail, web, and mobile). I validated the results through CloudWatch logs and the output S3 bucket.

![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white) ![Amazon SQS](https://img.shields.io/badge/Amazon-SQS-E7157B?style=flat-square&logo=amazonsqs&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white)

📄 [Português](Lab%2003%20-%20Building%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda/Lab%2003%20-%20Construir%20uma%20Arquitetura%20Serverless%20com%20SNS%2C%20SQS%20e%20Lambda.md) | 📄 [English](Lab%2003%20-%20Building%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda/Lab%2003%20-%20Build%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda.md)

---

### 🔹 Lab 04 – Event-Driven Architecture with API Gateway, EventBridge, and Lambda

I built a serverless, event-driven architecture to simulate a pizza-order workflow: integrated an **HTTP API** in API Gateway directly with an **EventBridge** custom event bus, which routed each stage (make, cook, deliver) to decoupled **Lambda** functions. In parallel, I implemented a **WebSocket API** backed by **DynamoDB** for connection tracking and real-time status streaming to the browser.

![Amazon API Gateway](https://img.shields.io/badge/Amazon-API%20Gateway-E7157B?style=flat-square&logo=amazonapigateway&logoColor=white) ![Amazon EventBridge](https://img.shields.io/badge/Amazon-EventBridge-E7157B?style=flat-square&logo=amazonaws&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white)

📄 [Português](Lab%2004%20-%20Event-Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%2C%20and%20Lambda/Lab%2004%20-%20Arquitetura%20Orientada%20a%20Eventos%20com%20API%20Gateway%2C%20EventBridge%20e%20Lambda.md) | 📄 [English](Lab%2004%20-%20Event-Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%2C%20and%20Lambda/Lab%2004%20-%20Event%20Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%20and%20Lambda.md)

---

### 🔹 Lab 05 – Build a Multi-Tier AWS Architecture

I designed and deployed a production-grade three-tier architecture for a fictional company: provisioned the network via **CloudFormation**, created an **Amazon Aurora** MySQL cluster with a replica in a different AZ, configured shared storage with **Amazon EFS**, distributed traffic with an **Application Load Balancer**, and built the application tier with an **Auto Scaling** group. The result was a proof-of-concept cloud migration with built-in high availability.

![Amazon VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon Aurora](https://img.shields.io/badge/Amazon-Aurora-3B48CC?style=flat-square&logo=amazonrds&logoColor=white) ![Amazon EFS](https://img.shields.io/badge/Amazon-EFS-569A31?style=flat-square&logo=amazonaws&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS CloudFormation](https://img.shields.io/badge/AWS-CloudFormation-E7157B?style=flat-square&logo=awscloudformation&logoColor=white)

📄 [Português](Lab%2005%20-%20Building%20an%20AWS%20Multi-Tier%20Architecture/Lab%2005%20-%20Crie%20uma%20Arquitetura%20Multicamadas%20na%20AWS.md) | 📄 [English](Lab%2005%20-%20Building%20an%20AWS%20Multi-Tier%20Architecture/Lab%2005%20-%20Build%20a%20Multi-Tier%20AWS%20Architecture.md)

---

### 🔹 Lab 06 – Working with Amazon Elastic Container Service

I registered a task definition with two containers and a shared volume, deployed an **Amazon ECS** service (EC2 launch type) integrated with a **Network Load Balancer**, executed a zero-downtime rolling update by creating a new task definition revision, and scaled task capacity horizontally. I learned how ECS ensures continuous availability and automatically manages the lifecycle of desired task replicas.

![Amazon ECS](https://img.shields.io/badge/Amazon-ECS-FF9900?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service/Lab%2006%20-%20Trabalhando%20com%20o%20Amazon%20Elastic%20Container%20Service.md) | 📄 [English](Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service/Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service.md)

---

### 🔹 Lab 07 – Building with Amazon RDS Databases

I validated a resilient, secure relational data tier: started from an **Amazon RDS MySQL** instance configured for **Multi-AZ**, implemented automatic credential rotation with **AWS Secrets Manager** via a Lambda function, enforced encrypted connections with SSL/TLS (TLS 1.3), and ran a live Multi-AZ failover test, confirming zero data loss (RPO = 0) during the instance switchover.

![Amazon RDS](https://img.shields.io/badge/Amazon-RDS-3B48CC?style=flat-square&logo=amazonrds&logoColor=white) ![AWS Secrets Manager](https://img.shields.io/badge/AWS-Secrets%20Manager-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white)

📄 [Português](Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases/Lab%2007%20-%20Construindo%20com%20Bancos%20de%20Dados%20Amazon%20RDS.md) | 📄 [English](Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases/Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases.md)

---

### 🔹 Lab 08 – Working with Amazon Redshift

I provisioned an **Amazon Redshift** cluster with two `ra3.large` nodes and loaded approximately 97 million US domestic flight records directly from **Amazon S3** using the `COPY` command. I ran analytical queries with `JOIN` across fact and dimension tables, analyzed execution plans with `EXPLAIN`, optimized tables with `DISTKEY` and `SORTKEY`, and monitored disk usage and query history from the console.

![Amazon Redshift](https://img.shields.io/badge/Amazon-Redshift-8C4FFF?style=flat-square&logo=amazonredshift&logoColor=white) ![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white)

📄 [Português](Lab%2008%20-%20Working%20with%20Amazon%20Redshift/Lab%2008%20-%20Trabalhando%20com%20Amazon%20Redshift.md) | 📄 [English](Lab%2008%20-%20Working%20with%20Amazon%20Redshift/Lab%2008%20-%20Working%20with%20Amazon%20Redshift.md)

---

### 🔹 Lab 09 – Launching and Managing a Web Application with AWS CloudFormation

I used **AWS CloudFormation** to create and evolve an entire web application from YAML templates without rebuilding the stack from scratch. I started with a simple S3 bucket, explored `DeletionPolicy: Retain`, then evolved the same stack in stages: instance type swap via parameter, tag and security rule addition, IAM profile swap, and finally a conversion to an application with **Auto Scaling** and **Elastic Load Balancing**.

![AWS CloudFormation](https://img.shields.io/badge/AWS-CloudFormation-E7157B?style=flat-square&logo=awscloudformation&logoColor=white) ![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation/Lab%2009%20-%20Provisionamento%20e%20Gerenciamento%20de%20Aplicacao%20Web%20com%20AWS%20CloudFormation.md) | 📄 [English](Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation/Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation.md)

---

### 🔹 Lab 10 – Serverless Architectures with DynamoDB, Kinesis, and Lambda

I explored two event-driven programming models with **AWS Lambda**: in the first, I connected a function to an **Amazon Kinesis** stream and compared the `Latest` and `Trim horizon` starting positions; in the second, I enabled **DynamoDB Streams** on a game-scores table and wrote a Node.js function that aggregates per-user results in a second table every time an insert is detected on the stream.

![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon Kinesis](https://img.shields.io/badge/Amazon-Kinesis-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white)

📄 [Português](Lab%2010%20-%20Serverless%20DDB%20Kinesis%20Lambda/Lab%2010%20-%20Arquiteturas%20Serverless%20com%20Amazon%20DynamoDB%20e%20Amazon%20Kinesis%20Streams%20com%20AWS%20Lambda.md) | 📄 [English](Lab%2010%20-%20Serverless%20DDB%20Kinesis%20Lambda/Lab%2010%20-%20Serverless%20Architectures%20with%20Amazon%20DynamoDB%20and%20Amazon%20Kinesis%20Streams%20with%20AWS%20Lambda.md)

---

### 🔹 Lab 11 – Building Highly Available Web Application

I built a WordPress application designed to stay online even if an entire Availability Zone fails: provisioned the network via **CloudFormation**, created an **Aurora MySQL** cluster with a cross-AZ replica, an **ElastiCache Memcached** cluster with two nodes, an **EFS** file system, an **Application Load Balancer**, and an **Auto Scaling** group. I then ran a chaos experiment with **AWS FIS** that terminated instances in one AZ and confirmed the site kept serving while Auto Scaling rebuilt capacity.

![AWS CloudFormation](https://img.shields.io/badge/AWS-CloudFormation-E7157B?style=flat-square&logo=awscloudformation&logoColor=white) ![Amazon Aurora](https://img.shields.io/badge/Amazon-Aurora-3B48CC?style=flat-square&logo=amazonrds&logoColor=white) ![Amazon ElastiCache](https://img.shields.io/badge/Amazon-ElastiCache-3B48CC?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EFS](https://img.shields.io/badge/Amazon-EFS-569A31?style=flat-square&logo=amazonaws&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS FIS](https://img.shields.io/badge/AWS-FIS-E7157B?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application/Lab%2011%20-%20Aplicacao%20Web%20Altamente%20Disponivel.md) | 📄 [English](Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application/Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application.md)

---

### 🔹 Lab 12 – Implement Custom Authentication with Amazon Cognito

I implemented a custom authentication flow in **Amazon Cognito**: instead of relying on the default username-and-password sign-in, I configured the user pool to present an extra challenge — a six-digit verification code generated on every sign-in attempt. I created three **Lambda** trigger functions (`DefineAuthChallenge`, `CreateAuthChallenge`, and `VerifyAuthChallengeResponse`), set up a test user, and validated each trigger with test events and **CloudWatch** logs.

![Amazon Cognito](https://img.shields.io/badge/Amazon-Cognito-DD344C?style=flat-square&logo=amazoncognito&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito/Lab%2012%20-%20Autenticacao%20Personalizada%20com%20Amazon%20Cognito.md) | 📄 [English](Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito/Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito.md)

---

### 🔹 Lab 13 – Troubleshooting Website Reachability behind a Load Balancer

I took on a real support ticket: a website hosted on two EC2 instances in private subnets behind an **Application Load Balancer** simply would not respond from the Internet. I identified and fixed every misconfiguration — wrong listener port (8080 → 80), incorrect Security Group rules, and a target group missing both servers as healthy targets — working only with existing resources. I then eliminated the single point of failure and validated high availability by deliberately stopping one instance.

![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)

📄 [Português](Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer/Lab%2013%20-%20Solucao%20de%20Problemas%20de%20Acessibilidade%20de%20Site%20atras%20de%20um%20Load%20Balancer.md) | 📄 [English](Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer/Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer.md)

---

### 🔹 Lab 14 – Evolution of a Website: From Single Server to Serverless

I followed the growth of a fictional ice cream shop through three architectural phases: I published a static flavors page to an **Amazon S3** bucket, verified the dynamic site running on an **EC2** instance with a LAMP stack, and migrated the data from local MySQL to **Amazon DynamoDB** when a viral traffic spike overwhelmed the server. The exercise clearly showed why each architectural stage exists and which problem it solves.

![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white)

📄 [Português](Lab%2014%20-%20Evolution%20of%20a%20website_%20Going%20from%20single%20server%20to%20serverless/Lab%2014%20-%20Evolucao%20de%20um%20Site%20-%20Do%20Servidor%20Unico%20ao%20Serverless.md) | 📄 [English](Lab%2014%20-%20Evolution%20of%20a%20website_%20Going%20from%20single%20server%20to%20serverless/Lab%2014%20-%20Evolution%20of%20a%20Website%20-%20From%20Single%20Server%20to%20Serverless.md)

---

### 🔹 Lab 15 – Configure DNS and Routing Policies with Amazon Route 53

I created a private hosted zone in **Amazon Route 53** and associated it with a VPC to manage internal DNS resolution without exposing resources to the public Internet. I registered A records for the web server and an alias record for an **Application Load Balancer**, implemented health checks based on a **CloudWatch** alarm (for private resources) and by direct endpoint (for public resources), and validated resolution behavior with `ping`, `nc`, `curl`, `nslookup`, and `dig` from a command host instance.

![Amazon Route 53](https://img.shields.io/badge/Amazon-Route%2053-8C4FFF?style=flat-square&logo=amazonroute53&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)

📄 [Português](Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053/Lab%2015%20-%20Configuracao%20de%20DNS%20e%20Politicas%20de%20Roteamento%20com%20Amazon%20Route%2053.md) | 📄 [English](Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053/Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053.md)

---

## 🧩 Cross-Cutting Themes

### 🔒 Security and Identity
Labs 01 (IAM), 02 (NACLs + SGs), 07 (RDS + Secrets Manager), 12 (Cognito)

### ⚡ Serverless and Event-Driven
Labs 03 (SNS + SQS + Lambda Fan-out), 04 (EventBridge + API Gateway + WebSocket), 10 (Kinesis + DynamoDB Streams + Lambda), 14 (Static → Serverless evolution)

### 🌐 Networking and High Availability
Labs 02 (VPC + NACLs), 05 (Multi-Tier + Multi-AZ), 11 (HA WordPress + FIS), 13 (ALB Troubleshooting), 15 (Route 53)

### 🗄️ Databases
Labs 07 (RDS Multi-AZ), 08 (Redshift analytics), 10 (DynamoDB Streams)

### 📦 Containers and Infrastructure as Code
Labs 06 (ECS), 09 (CloudFormation), 11 (CloudFormation + HA)

### 📊 Observability and Analytics
Labs 08 (Redshift), 10 (CloudWatch + Kinesis), 15 (CloudWatch Health Checks)

---

## ☁️ Services Covered

![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)
![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white)
![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white)
![Amazon EFS](https://img.shields.io/badge/Amazon-EFS-569A31?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white)
![Amazon SQS](https://img.shields.io/badge/Amazon-SQS-E7157B?style=flat-square&logo=amazonsqs&logoColor=white)
![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white)
![Amazon API Gateway](https://img.shields.io/badge/Amazon-API%20Gateway-E7157B?style=flat-square&logo=amazonapigateway&logoColor=white)
![Amazon EventBridge](https://img.shields.io/badge/Amazon-EventBridge-E7157B?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white)
![Amazon Aurora](https://img.shields.io/badge/Amazon-Aurora-3B48CC?style=flat-square&logo=amazonrds&logoColor=white)
![Amazon RDS](https://img.shields.io/badge/Amazon-RDS-3B48CC?style=flat-square&logo=amazonrds&logoColor=white)
![Amazon ECS](https://img.shields.io/badge/Amazon-ECS-FF9900?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon Redshift](https://img.shields.io/badge/Amazon-Redshift-8C4FFF?style=flat-square&logo=amazonredshift&logoColor=white)
![AWS CloudFormation](https://img.shields.io/badge/AWS-CloudFormation-E7157B?style=flat-square&logo=awscloudformation&logoColor=white)
![Amazon Kinesis](https://img.shields.io/badge/Amazon-Kinesis-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon ElastiCache](https://img.shields.io/badge/Amazon-ElastiCache-3B48CC?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon Cognito](https://img.shields.io/badge/Amazon-Cognito-DD344C?style=flat-square&logo=amazoncognito&logoColor=white)
![Amazon Route 53](https://img.shields.io/badge/Amazon-Route%2053-8C4FFF?style=flat-square&logo=amazonroute53&logoColor=white)
![AWS Secrets Manager](https://img.shields.io/badge/AWS-Secrets%20Manager-DD344C?style=flat-square&logo=amazonaws&logoColor=white)
![AWS Systems Manager](https://img.shields.io/badge/AWS-Systems%20Manager-232F3E?style=flat-square&logo=amazonaws&logoColor=white)
![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white)
![AWS FIS](https://img.shields.io/badge/AWS-FIS-E7157B?style=flat-square&logo=amazonaws&logoColor=white)

| Service | Labs where it appears |
|---------|----------------------|
| AWS IAM | Labs 01, 07, 09 |
| Amazon VPC | Labs 02, 05, 11, 13, 15 |
| Amazon EC2 | Labs 02, 05, 06, 09, 11, 13, 14 |
| EC2 Auto Scaling | Labs 05, 09, 11 |
| Elastic Load Balancing (ALB/NLB) | Labs 05, 06, 09, 11, 13, 15 |
| Amazon S3 | Labs 03, 08, 09, 14 |
| Amazon EFS | Labs 05, 11 |
| Amazon SNS | Lab 03 |
| Amazon SQS | Lab 03 |
| AWS Lambda | Labs 03, 04, 07, 10, 12 |
| Amazon API Gateway | Lab 04 |
| Amazon EventBridge | Lab 04 |
| Amazon DynamoDB | Labs 04, 10, 14 |
| Amazon Aurora | Labs 05, 11 |
| Amazon RDS (MySQL) | Lab 07 |
| Amazon ECS | Lab 06 |
| Amazon Redshift | Lab 08 |
| AWS CloudFormation | Labs 05, 09, 11 |
| Amazon Kinesis | Lab 10 |
| Amazon ElastiCache (Memcached) | Lab 11 |
| Amazon Cognito | Lab 12 |
| Amazon Route 53 | Lab 15 |
| AWS Secrets Manager | Lab 07 |
| AWS Systems Manager (Session Manager) | Labs 02, 07, 14 |
| Amazon CloudWatch | Labs 08, 10, 12, 15 |
| AWS FIS | Lab 11 |

---

## 🧭 Navigation

- [⬅️ Main README](../README.en.md)
- [➡️ Mandatory Labs](../Mandatory%20Labs/README.en.md)

---

## 👤 Author

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-lucaspimentabarretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto)
[![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Optional labs completed on the AWS Skill Builder platform 🚀</p>
