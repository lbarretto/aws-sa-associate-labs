<div align="center">

# 🧪 Optional Labs

<img src="../docs/images/cover-optional.png" alt="Capa da trilha Optional Labs" width="100%" />

**Trilha de laboratórios opcionais realizados na plataforma AWS Skill Builder**

**Português** | [English](README.en.md)

![Tema](https://img.shields.io/badge/Tema-Optional%20Labs-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2E7D32?style=flat-square) ![Labs](https://img.shields.io/badge/Labs-15%20laborat%C3%B3rios-232F3E?style=flat-square)

![Objetivo](https://img.shields.io/badge/Objetivo-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Plataforma](https://img.shields.io/badge/Plataforma-AWS%20Skill%20Builder-FF9900?style=flat-square&logo=amazonaws&logoColor=white) ![Idioma](https://img.shields.io/badge/Idioma-Portugu%C3%AAs%20(BR)-2E7D32?style=flat-square)

⬅️ [Voltar ao README principal](../README.md)

</div>

---

## 📑 Sumário

- [📖 Sobre a Trilha](#-sobre-a-trilha)
- [🗺️ Visão Geral dos Labs](#️-visão-geral-dos-labs)
- [🧪 Laboratórios](#-laboratórios)
- [🧩 Temas Transversais](#-temas-transversais)
- [☁️ Serviços Abordados](#️-serviços-abordados)
- [🧭 Navegação](#-navegação)
- [👤 Autor](#-autor)

---

## 📖 Sobre a Trilha

Os labs desta trilha são os exercícios opcionais que completei de forma autônoma na plataforma **AWS Skill Builder**, paralelamente ao currículo obrigatório do programa Escola da Nuvem. Escolhi os títulos que cobriam tópicos não aprofundados nos labs obrigatórios — como VPC, containers, bancos de dados relacionais e não relacionais, data warehousing, IaC, alta disponibilidade comprovada em caos e roteamento DNS.

Com 15 labs, essa trilha praticamente dobrou minha cobertura hands-on dos domínios do SAA-C03 e consolidou padrões de arquitetura que aparecem com frequência nas questões do exame: multi-tier, event-driven, serverless, resiliência a falhas de AZ e troubleshooting de redes.

> 💡 *Cada lab opcional foi uma escolha deliberada para fechar uma lacuna específica do meu repertório. No fim, a soma desses exercícios traduziu teoria em arquitetura prática.*

---

## 🗺️ Visão Geral dos Labs

| Lab | Tema | Serviços | Acesso |
|-----|------|----------|--------|
| Lab 01 | Controle de acesso com IAM | IAM, EC2, S3 | [📄 PT](Lab%2001%20-%20Introduction%20to%20AWS%20IAM/Lab%2001%20-%20Introducao%20ao%20AWS%20IAM.md) \| [📄 EN](Lab%2001%20-%20Introduction%20to%20AWS%20IAM/Lab%2001%20-%20Introduction%20to%20AWS%20IAM.md) |
| Lab 02 | NACLs e Security Groups na VPC | VPC, EC2, Session Manager | [📄 PT](Lab%2002%20-%20Configuring%20Network%20ACLs%20and%20Security%20Groups%20in%20Amazon%20VPC/Lab%2002%20-%20Configurar%20Network%20Access%20Control%20Lists%20e%20Security%20Groups%20no%20Amazon%20VPC.md) \| [📄 EN](Lab%2002%20-%20Configuring%20Network%20ACLs%20and%20Security%20Groups%20in%20Amazon%20VPC/Lab%2002%20-%20Configure%20Network%20Access%20Control%20Lists%20and%20Security%20Groups%20in%20Amazon%20VPC.md) |
| Lab 03 | Arquitetura serverless com fan-out | SNS, SQS, Lambda, S3 | [📄 PT](Lab%2003%20-%20Building%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda/Lab%2003%20-%20Construir%20uma%20Arquitetura%20Serverless%20com%20SNS%2C%20SQS%20e%20Lambda.md) \| [📄 EN](Lab%2003%20-%20Building%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda/Lab%2003%20-%20Build%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda.md) |
| Lab 04 | Arquitetura orientada a eventos | API Gateway, EventBridge, Lambda, DynamoDB | [📄 PT](Lab%2004%20-%20Event-Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%2C%20and%20Lambda/Lab%2004%20-%20Arquitetura%20Orientada%20a%20Eventos%20com%20API%20Gateway%2C%20EventBridge%20e%20Lambda.md) \| [📄 EN](Lab%2004%20-%20Event-Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%2C%20and%20Lambda/Lab%2004%20-%20Event%20Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%20and%20Lambda.md) |
| Lab 05 | Arquitetura multi-tier na AWS | VPC, Aurora, EFS, ALB, Auto Scaling, CloudFormation | [📄 PT](Lab%2005%20-%20Building%20an%20AWS%20Multi-Tier%20Architecture/Lab%2005%20-%20Crie%20uma%20Arquitetura%20Multicamadas%20na%20AWS.md) \| [📄 EN](Lab%2005%20-%20Building%20an%20AWS%20Multi-Tier%20Architecture/Lab%2005%20-%20Build%20a%20Multi-Tier%20AWS%20Architecture.md) |
| Lab 06 | Containers com Amazon ECS | ECS, EC2, NLB | [📄 PT](Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service/Lab%2006%20-%20Trabalhando%20com%20o%20Amazon%20Elastic%20Container%20Service.md) \| [📄 EN](Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service/Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service.md) |
| Lab 07 | Banco de dados RDS com alta disponibilidade | RDS MySQL, Secrets Manager, EC2, Lambda | [📄 PT](Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases/Lab%2007%20-%20Construindo%20com%20Bancos%20de%20Dados%20Amazon%20RDS.md) \| [📄 EN](Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases/Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases.md) |
| Lab 08 | Data warehouse com Amazon Redshift | Redshift, S3, IAM, CloudWatch | [📄 PT](Lab%2008%20-%20Working%20with%20Amazon%20Redshift/Lab%2008%20-%20Trabalhando%20com%20Amazon%20Redshift.md) \| [📄 EN](Lab%2008%20-%20Working%20with%20Amazon%20Redshift/Lab%2008%20-%20Working%20with%20Amazon%20Redshift.md) |
| Lab 09 | Infraestrutura como código com CloudFormation | CloudFormation, S3, EC2, Auto Scaling, ELB | [📄 PT](Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation/Lab%2009%20-%20Provisionamento%20e%20Gerenciamento%20de%20Aplicacao%20Web%20com%20AWS%20CloudFormation.md) \| [📄 EN](Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation/Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation.md) |
| Lab 10 | Arquiteturas serverless com Kinesis e DynamoDB | Lambda, Kinesis, DynamoDB, CloudWatch | [📄 PT](Lab%2010%20-%20Serverless%20DDB%20Kinesis%20Lambda/Lab%2010%20-%20Arquiteturas%20Serverless%20com%20Amazon%20DynamoDB%20e%20Amazon%20Kinesis%20Streams%20com%20AWS%20Lambda.md) \| [📄 EN](Lab%2010%20-%20Serverless%20DDB%20Kinesis%20Lambda/Lab%2010%20-%20Serverless%20Architectures%20with%20Amazon%20DynamoDB%20and%20Amazon%20Kinesis%20Streams%20with%20AWS%20Lambda.md) |
| Lab 11 | Aplicação WordPress altamente disponível | CloudFormation, Aurora, ElastiCache, EFS, ALB, Auto Scaling, FIS | [📄 PT](Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application/Lab%2011%20-%20Aplicacao%20Web%20Altamente%20Disponivel.md) \| [📄 EN](Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application/Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application.md) |
| Lab 12 | Autenticação personalizada com Cognito | Cognito, Lambda, CloudWatch, IAM | [📄 PT](Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito/Lab%2012%20-%20Autenticacao%20Personalizada%20com%20Amazon%20Cognito.md) \| [📄 EN](Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito/Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito.md) |
| Lab 13 | Troubleshooting de ALB e alta disponibilidade | ALB, VPC, EC2 | [📄 PT](Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer/Lab%2013%20-%20Solucao%20de%20Problemas%20de%20Acessibilidade%20de%20Site%20atras%20de%20um%20Load%20Balancer.md) \| [📄 EN](Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer/Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer.md) |
| Lab 14 | Evolução de site: estático → serverless | S3, EC2, DynamoDB | [📄 PT](Lab%2014%20-%20Evolution%20of%20a%20website_%20Going%20from%20single%20server%20to%20serverless/Lab%2014%20-%20Evolucao%20de%20um%20Site%20-%20Do%20Servidor%20Unico%20ao%20Serverless.md) \| [📄 EN](Lab%2014%20-%20Evolution%20of%20a%20website_%20Going%20from%20single%20server%20to%20serverless/Lab%2014%20-%20Evolution%20of%20a%20Website%20-%20From%20Single%20Server%20to%20Serverless.md) |
| Lab 15 | DNS e políticas de roteamento com Route 53 | Route 53, ALB, CloudWatch, EC2 | [📄 PT](Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053/Lab%2015%20-%20Configuracao%20de%20DNS%20e%20Politicas%20de%20Roteamento%20com%20Amazon%20Route%2053.md) \| [📄 EN](Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053/Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053.md) |

---

## 🧪 Laboratórios

### 🔹 Lab 01 – Introdução ao AWS IAM

Explorei usuários, grupos e políticas IAM pré-criados em um cenário empresarial real: associei três usuários aos grupos corretos (`S3-Support`, `EC2-Support` e `EC2-Admin`), inspecionei as políticas gerenciadas e inline de cada grupo e validei as fronteiras de acesso em **Amazon EC2** e **Amazon S3**. Aprendi na prática como o princípio do menor privilégio se traduz em configuração de RBAC no console.

![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white)

📄 [Português](Lab%2001%20-%20Introduction%20to%20AWS%20IAM/Lab%2001%20-%20Introducao%20ao%20AWS%20IAM.md) | 📄 [English](Lab%2001%20-%20Introduction%20to%20AWS%20IAM/Lab%2001%20-%20Introduction%20to%20AWS%20IAM.md)

---

### 🔹 Lab 02 – Configurar NACLs e Security Groups no Amazon VPC

Implementei defesa em profundidade para redes VPC: criei duas **Network ACLs** do zero, associei cada uma a uma sub-rede pública distinta e defini regras de entrada e saída. Ajustei regras de entrada nos **Security Groups** de duas instâncias EC2 (HTTP, HTTPS e ICMP) e usei `ping` via **Session Manager** para diagnosticar e corrigir um problema de conectividade causado por regra faltante na NACL.

![Amazon VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS Systems Manager](https://img.shields.io/badge/AWS-Systems%20Manager-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2002%20-%20Configuring%20Network%20ACLs%20and%20Security%20Groups%20in%20Amazon%20VPC/Lab%2002%20-%20Configurar%20Network%20Access%20Control%20Lists%20e%20Security%20Groups%20no%20Amazon%20VPC.md) | 📄 [English](Lab%2002%20-%20Configuring%20Network%20ACLs%20and%20Security%20Groups%20in%20Amazon%20VPC/Lab%2002%20-%20Configure%20Network%20Access%20Control%20Lists%20and%20Security%20Groups%20in%20Amazon%20VPC.md)

---

### 🔹 Lab 03 – Arquitetura Serverless com SNS, SQS e Lambda

Arquitetei e implantei um pipeline serverless de processamento de imagens usando o padrão **fan-out**: configurei notificações de evento do S3 para publicar em um tópico **SNS**, que distribuiu mensagens para três filas **SQS** independentes, cada uma acionando uma função **Lambda** distinta para gerar variantes redimensionadas (thumbnail, web e mobile) da imagem. Validei o resultado nos logs do CloudWatch e no bucket de saída.

![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white) ![Amazon SQS](https://img.shields.io/badge/Amazon-SQS-E7157B?style=flat-square&logo=amazonsqs&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white)

📄 [Português](Lab%2003%20-%20Building%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda/Lab%2003%20-%20Construir%20uma%20Arquitetura%20Serverless%20com%20SNS%2C%20SQS%20e%20Lambda.md) | 📄 [English](Lab%2003%20-%20Building%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda/Lab%2003%20-%20Build%20a%20Serverless%20Architecture%20with%20SNS%2C%20SQS%2C%20and%20Lambda.md)

---

### 🔹 Lab 04 – Arquitetura Orientada a Eventos com API Gateway, EventBridge e Lambda

Construí uma arquitetura serverless orientada a eventos para simular um fluxo de pedidos de pizza: integrei uma **HTTP API** no API Gateway diretamente com um barramento de eventos do **EventBridge**, que roteou cada estágio (fazer, cozinhar, entregar) para funções **Lambda** desacopladas. Em paralelo, implementei uma **WebSocket API** com persistência de conexões em **DynamoDB** para transmitir atualizações de estado em tempo real ao navegador.

![Amazon API Gateway](https://img.shields.io/badge/Amazon-API%20Gateway-E7157B?style=flat-square&logo=amazonapigateway&logoColor=white) ![Amazon EventBridge](https://img.shields.io/badge/Amazon-EventBridge-E7157B?style=flat-square&logo=amazonaws&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white)

📄 [Português](Lab%2004%20-%20Event-Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%2C%20and%20Lambda/Lab%2004%20-%20Arquitetura%20Orientada%20a%20Eventos%20com%20API%20Gateway%2C%20EventBridge%20e%20Lambda.md) | 📄 [English](Lab%2004%20-%20Event-Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%2C%20and%20Lambda/Lab%2004%20-%20Event%20Driven%20Architecture%20with%20API%20Gateway%2C%20EventBridge%20and%20Lambda.md)

---

### 🔹 Lab 05 – Arquitetura Multi-Tier na AWS

Projetei e implantei uma arquitetura de três camadas em produção para uma empresa fictícia: provisionei a rede via **CloudFormation**, criei um cluster **Amazon Aurora** MySQL com réplica em AZ distinta, configurei armazenamento compartilhado com **Amazon EFS**, distribuí o tráfego com um **Application Load Balancer** e construí a camada de aplicação com um grupo de **Auto Scaling**. O resultado foi uma prova de conceito de migração de portal web on-premises para AWS com alta disponibilidade.

![Amazon VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon Aurora](https://img.shields.io/badge/Amazon-Aurora-3B48CC?style=flat-square&logo=amazonrds&logoColor=white) ![Amazon EFS](https://img.shields.io/badge/Amazon-EFS-569A31?style=flat-square&logo=amazonaws&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS CloudFormation](https://img.shields.io/badge/AWS-CloudFormation-E7157B?style=flat-square&logo=awscloudformation&logoColor=white)

📄 [Português](Lab%2005%20-%20Building%20an%20AWS%20Multi-Tier%20Architecture/Lab%2005%20-%20Crie%20uma%20Arquitetura%20Multicamadas%20na%20AWS.md) | 📄 [English](Lab%2005%20-%20Building%20an%20AWS%20Multi-Tier%20Architecture/Lab%2005%20-%20Build%20a%20Multi-Tier%20AWS%20Architecture.md)

---

### 🔹 Lab 06 – Trabalhando com o Amazon Elastic Container Service

Registrei uma definição de task com dois containers e volume compartilhado, implantei um serviço **Amazon ECS** (launch type EC2) integrado a um **Network Load Balancer**, executei uma atualização com zero downtime criando uma nova revisão da task definition e escalei horizontalmente o número de tasks em execução. Aprendi como o ECS garante disponibilidade contínua e gerencia o ciclo de vida das réplicas.

![Amazon ECS](https://img.shields.io/badge/Amazon-ECS-FF9900?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service/Lab%2006%20-%20Trabalhando%20com%20o%20Amazon%20Elastic%20Container%20Service.md) | 📄 [English](Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service/Lab%2006%20-%20Working%20with%20Amazon%20Elastic%20Container%20Service.md)

---

### 🔹 Lab 07 – Construindo com Amazon RDS Databases

Validei uma camada de dados relacional resiliente e segura: parti de uma instância **Amazon RDS MySQL** configurada para **Multi-AZ**, implementei rotação automática de credenciais com o **AWS Secrets Manager** via função Lambda, estabeleci conexões criptografadas com SSL/TLS (TLS 1.3) e realizei um teste de failover Multi-AZ em tempo real, confirmando zero perda de dados (RPO = 0) durante a troca de instâncias.

![Amazon RDS](https://img.shields.io/badge/Amazon-RDS-3B48CC?style=flat-square&logo=amazonrds&logoColor=white) ![AWS Secrets Manager](https://img.shields.io/badge/AWS-Secrets%20Manager-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white)

📄 [Português](Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases/Lab%2007%20-%20Construindo%20com%20Bancos%20de%20Dados%20Amazon%20RDS.md) | 📄 [English](Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases/Lab%2007%20-%20Building%20with%20Amazon%20RDS%20Databases.md)

---

### 🔹 Lab 08 – Trabalhando com Amazon Redshift

Provisionei um cluster **Amazon Redshift** com dois nós `ra3.large` e carreguei cerca de 97 milhões de registros de voos domésticos dos EUA diretamente do **Amazon S3** com o comando `COPY`. Executei consultas analíticas com `JOIN` entre tabelas de fatos e dimensão, analisei planos de execução com `EXPLAIN`, otimizei tabelas com `DISTKEY` e `SORTKEY` e acompanhei uso de disco e histórico de queries pelo console.

![Amazon Redshift](https://img.shields.io/badge/Amazon-Redshift-8C4FFF?style=flat-square&logo=amazonredshift&logoColor=white) ![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white)

📄 [Português](Lab%2008%20-%20Working%20with%20Amazon%20Redshift/Lab%2008%20-%20Trabalhando%20com%20Amazon%20Redshift.md) | 📄 [English](Lab%2008%20-%20Working%20with%20Amazon%20Redshift/Lab%2008%20-%20Working%20with%20Amazon%20Redshift.md)

---

### 🔹 Lab 09 – Provisionamento e Gerenciamento com AWS CloudFormation

Usei o **AWS CloudFormation** para criar e evoluir uma aplicação web inteira a partir de templates YAML, sem reconstruir o stack do zero. Comecei com um bucket S3 simples, explorei o comportamento de `DeletionPolicy: Retain`, depois evolui o mesmo stack em estágios: troca de tipo de instância via parâmetro, adição de tag e regra de segurança, troca de perfil IAM e finalmente conversão para uma aplicação com **Auto Scaling** e **Elastic Load Balancing**.

![AWS CloudFormation](https://img.shields.io/badge/AWS-CloudFormation-E7157B?style=flat-square&logo=awscloudformation&logoColor=white) ![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation/Lab%2009%20-%20Provisionamento%20e%20Gerenciamento%20de%20Aplicacao%20Web%20com%20AWS%20CloudFormation.md) | 📄 [English](Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation/Lab%2009%20-%20Launching%20and%20Managing%20a%20Web%20Application%20with%20AWS%20CloudFormation.md)

---

### 🔹 Lab 10 – Arquiteturas Serverless com DynamoDB, Kinesis e Lambda

Explorei dois modelos de programação orientada a eventos com **AWS Lambda**: no primeiro, conectei uma função a um stream do **Amazon Kinesis** e comparei os pontos de leitura *Latest* e *Trim horizon*; no segundo, habilitei o **DynamoDB Streams** em uma tabela de pontuações e escrevi uma função Node.js que agrega resultados por usuário em uma segunda tabela a cada inserção detectada no stream.

![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon Kinesis](https://img.shields.io/badge/Amazon-Kinesis-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white)

📄 [Português](Lab%2010%20-%20Serverless%20DDB%20Kinesis%20Lambda/Lab%2010%20-%20Arquiteturas%20Serverless%20com%20Amazon%20DynamoDB%20e%20Amazon%20Kinesis%20Streams%20com%20AWS%20Lambda.md) | 📄 [English](Lab%2010%20-%20Serverless%20DDB%20Kinesis%20Lambda/Lab%2010%20-%20Serverless%20Architectures%20with%20Amazon%20DynamoDB%20and%20Amazon%20Kinesis%20Streams%20with%20AWS%20Lambda.md)

---

### 🔹 Lab 11 – Aplicação Web Altamente Disponível

Construí uma aplicação WordPress projetada para sobreviver à perda de uma AZ inteira: provisionei a rede via **CloudFormation**, criei um cluster **Aurora MySQL** com réplica, um cache **ElastiCache Memcached** com dois nós, um sistema de arquivos **EFS**, um **Application Load Balancer** e um grupo de **Auto Scaling**. No final, executei um experimento de caos com o **AWS FIS** que terminou as instâncias de uma AZ e confirmei que o site continuou respondendo enquanto o Auto Scaling reconstruía a capacidade.

![AWS CloudFormation](https://img.shields.io/badge/AWS-CloudFormation-E7157B?style=flat-square&logo=awscloudformation&logoColor=white) ![Amazon Aurora](https://img.shields.io/badge/Amazon-Aurora-3B48CC?style=flat-square&logo=amazonrds&logoColor=white) ![Amazon ElastiCache](https://img.shields.io/badge/Amazon-ElastiCache-3B48CC?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EFS](https://img.shields.io/badge/Amazon-EFS-569A31?style=flat-square&logo=amazonaws&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS FIS](https://img.shields.io/badge/AWS-FIS-E7157B?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application/Lab%2011%20-%20Aplicacao%20Web%20Altamente%20Disponivel.md) | 📄 [English](Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application/Lab%2011%20-%20Building%20Highly%20Available%20Web%20Application.md)

---

### 🔹 Lab 12 – Autenticação Personalizada com Amazon Cognito

Implementei um fluxo de autenticação customizado no **Amazon Cognito**: em vez do login padrão, configurei o user pool para apresentar um desafio extra — um código de verificação de seis dígitos gerado a cada tentativa. Criei três funções **Lambda** como triggers (`DefineAuthChallenge`, `CreateAuthChallenge` e `VerifyAuthChallengeResponse`), criei um usuário de teste e validei cada trigger com eventos de teste e logs do **CloudWatch**.

![Amazon Cognito](https://img.shields.io/badge/Amazon-Cognito-DD344C?style=flat-square&logo=amazoncognito&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito/Lab%2012%20-%20Autenticacao%20Personalizada%20com%20Amazon%20Cognito.md) | 📄 [English](Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito/Lab%2012%20-%20Implement%20Custom%20Authentication%20with%20Amazon%20Cognito.md)

---

### 🔹 Lab 13 – Troubleshooting de Acessibilidade de Site atrás de um Load Balancer

Assumi um chamado de suporte real: um site hospedado em duas instâncias EC2 em sub-redes privadas atrás de um **Application Load Balancer** simplesmente não respondia pela Internet. Identifiquei e corrigi todas as más configurações — listener na porta errada (8080 → 80), regras de Security Group incorretas e target group sem os dois servidores como alvos saudáveis — trabalhando apenas com recursos já existentes, sem criar nada novo. Depois, eliminei o ponto único de falha e validei a alta disponibilidade parando uma das instâncias.

![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)

📄 [Português](Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer/Lab%2013%20-%20Solucao%20de%20Problemas%20de%20Acessibilidade%20de%20Site%20atras%20de%20um%20Load%20Balancer.md) | 📄 [English](Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer/Lab%2013%20-%20Troubleshooting%20Website%20Reachability%20behind%20a%20Load%20Balancer.md)

---

### 🔹 Lab 14 – Evolução de um Site: do Servidor Único ao Serverless

Acompanhei o crescimento de uma sorveteria fictícia em três fases arquiteturais: publiquei o site estático de sabores em um bucket **Amazon S3**, verifiquei o site dinâmico rodando em uma instância **EC2** com pilha LAMP e banco MariaDB, e migrei os dados do MySQL local para o **Amazon DynamoDB** quando o tráfego viral saturou o servidor. O exercício demonstrou com clareza por que cada estágio da evolução existe e qual problema ele resolve.

![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white)

📄 [Português](Lab%2014%20-%20Evolution%20of%20a%20website_%20Going%20from%20single%20server%20to%20serverless/Lab%2014%20-%20Evolucao%20de%20um%20Site%20-%20Do%20Servidor%20Unico%20ao%20Serverless.md) | 📄 [English](Lab%2014%20-%20Evolution%20of%20a%20website_%20Going%20from%20single%20server%20to%20serverless/Lab%2014%20-%20Evolution%20of%20a%20Website%20-%20From%20Single%20Server%20to%20Serverless.md)

---

### 🔹 Lab 15 – Configuração de DNS e Políticas de Roteamento com Amazon Route 53

Criei uma zona hospedada privada no **Amazon Route 53** e a associei a uma VPC para gerenciar resolução de DNS interna sem expor recursos à Internet. Registrei registros A para o servidor web e um registro alias para um **Application Load Balancer**, implementei health checks baseados em alarme do **CloudWatch** (para recursos privados) e por endpoint direto (para recursos públicos), e validei comportamento com `ping`, `nc`, `curl`, `nslookup` e `dig` a partir de uma instância de comando.

![Amazon Route 53](https://img.shields.io/badge/Amazon-Route%2053-8C4FFF?style=flat-square&logo=amazonroute53&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)

📄 [Português](Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053/Lab%2015%20-%20Configuracao%20de%20DNS%20e%20Politicas%20de%20Roteamento%20com%20Amazon%20Route%2053.md) | 📄 [English](Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053/Lab%2015%20-%20Configure%20DNS%20and%20Routing%20Policies%20with%20Amazon%20Route%2053.md)

---

## 🧩 Temas Transversais

### 🔒 Segurança e Identidade
Labs 01 (IAM), 02 (NACLs + SGs), 07 (RDS + Secrets Manager), 12 (Cognito)

### ⚡ Serverless e Orientado a Eventos
Labs 03 (SNS + SQS + Lambda Fan-out), 04 (EventBridge + API Gateway + WebSocket), 10 (Kinesis + DynamoDB Streams + Lambda), 14 (Evolução estático → serverless)

### 🌐 Redes e Alta Disponibilidade
Labs 02 (VPC + NACLs), 05 (Multi-Tier + Multi-AZ), 11 (HA WordPress + FIS), 13 (ALB Troubleshooting), 15 (Route 53)

### 🗄️ Bancos de Dados
Labs 07 (RDS Multi-AZ), 08 (Redshift analytics), 10 (DynamoDB Streams)

### 📦 Containers e Infraestrutura como Código
Labs 06 (ECS), 09 (CloudFormation), 11 (CloudFormation + HA)

### 📊 Observabilidade e Analytics
Labs 08 (Redshift), 10 (CloudWatch + Kinesis), 15 (CloudWatch Health Checks)

---

## ☁️ Serviços Abordados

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

| Serviço | Labs em que aparece |
|---------|---------------------|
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

## 🧭 Navegação

- [⬅️ README principal](../README.md)
- [➡️ Mandatory Labs](../Mandatory%20Labs/README.md)

---

## 👤 Autor

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-lucaspimentabarretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto)
[![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Laboratórios opcionais realizados na plataforma AWS Skill Builder 🚀</p>
