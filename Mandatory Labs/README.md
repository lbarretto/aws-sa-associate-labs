<div align="center">

# 📋 Mandatory Labs

<img src="../docs/images/cover-mandatory.png" alt="Capa da trilha Mandatory Labs" width="100%" />

**Trilha de laboratórios obrigatórios do programa Escola da Nuvem – Turma C10 OUT – DPCN 19**

**Português** | [English](README.en.md)

![Tema](https://img.shields.io/badge/Tema-Mandatory%20Labs-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2E7D32?style=flat-square) ![Labs](https://img.shields.io/badge/Labs-8%20laborat%C3%B3rios-232F3E?style=flat-square)

![Objetivo](https://img.shields.io/badge/Objetivo-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Escola da Nuvem](https://img.shields.io/badge/Escola%20da%20Nuvem-Turma%20C10%20OUT%20--%20DPCN%2019-0A66C2?style=flat-square) ![Idioma](https://img.shields.io/badge/Idioma-Portugu%C3%AAs%20(BR)-2E7D32?style=flat-square)

⬅️ [Voltar ao README principal](../README.md)

</div>

---

## 📑 Sumário

- [📖 Sobre a Trilha](#-sobre-a-trilha)
- [🗺️ Visão Geral dos Labs](#️-visão-geral-dos-labs)
- [🧪 Laboratórios](#-laboratórios)
- [☁️ Serviços Abordados](#️-serviços-abordados)
- [🧭 Navegação](#-navegação)
- [👤 Autor](#-autor)

---

## 📖 Sobre a Trilha

Os laboratórios desta trilha fazem parte do currículo obrigatório que cumpri no programa **Escola da Nuvem** (Turma C10 OUT – DPCN 19). Cada exercício foi desenhado para cobrir fundamentos práticos do exame SAA-C03, indo de governança financeira e segurança de identidade até storage distribuído, compute elástico, mensageria assíncrona, monitoramento e uma aplicação serverless completa.

Executei todos os oito labs em ambientes reais da AWS com permissões IAM restritas ao escopo do exercício. A sequência progressiva foi pensada para construir o repertório de forma cumulativa: o que aprendi em um lab apareceu de novo nos seguintes, aprofundando o entendimento a cada volta.

> 💡 *Os labs obrigatórios foram a base prática da minha preparação. Sem eles, os conceitos do exame teriam ficado no papel.*

---

## 🗺️ Visão Geral dos Labs

| Lab | Tema | Serviços | Acesso |
|-----|------|----------|--------|
| Lab 01 | Governança de custos com alertas | AWS Budgets, SNS | [📄 PT](Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget/Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget.md) \| [📄 EN](Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget/Lab%2001%20-%20AWS%20Budget%20Creation.md) |
| Lab 02 | Credenciais temporárias com STS | AWS STS, AWS IAM, CloudShell | [📄 PT](Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29/Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29.md) \| [📄 EN](Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29/Lab%2002%20-%20AWS%20Security%20Token%20Service%20%28STS%29.md) |
| Lab 03 | S3: versionamento, ciclo de vida e logs | Amazon S3, S3 Glacier | [📄 PT](Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs/Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs.md) \| [📄 EN](Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs/Lab%2003%20-%20Amazon%20S3%20Basic%2C%20Advanced%2C%20and%20Access%20Logs.md) |
| Lab 04 | Sistema de arquivos compartilhado | Amazon EFS, EC2, IAM, SSM | [📄 PT](Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator/Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator.md) \| [📄 EN](Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator/Lab%2004%20-%20Shared%20File%20System%20with%20Amazon%20EFS%20and%20FileGator.md) |
| Lab 05 | Auto Scaling e balanceamento de carga | EC2, Auto Scaling, ELB | [📄 PT](Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer/Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer.md) \| [📄 EN](Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer/Lab%2005%20-%20Auto%20Scaling%20and%20Elastic%20Load%20Balancer.md) |
| Lab 06 | Notificações de eventos do S3 | Amazon S3, SNS, SQS | [📄 PT](Lab%2006%20-%20Notifica%C3%A7%C3%B5es%20de%20UploadExclus%C3%A3o%20no%20S3%20com%20SNS%20e%20SQS/Lab%2006%20-%20Notificacoes%20de%20Upload%20e%20Exclusao%20no%20S3%20com%20SNS%20e%20SQS.md) \| [📄 EN](Lab%2006%20-%20Notifica%C3%A7%C3%B5es%20de%20UploadExclus%C3%A3o%20no%20S3%20com%20SNS%20e%20SQS/Lab%2006%20-%20S3%20Upload%20and%20Delete%20Notifications%20with%20SNS%20and%20SQS.md) |
| Lab 07 | Monitoramento e alarmes de CPU | EC2, CloudWatch, SNS | [📄 PT](Lab%2007%20-%20Monitoramento%20com%20CloudWatch/Lab%2007%20-%20Monitoramento%20com%20CloudWatch.md) \| [📄 EN](Lab%2007%20-%20Monitoramento%20com%20CloudWatch/Lab%2007%20-%20Monitoring%20with%20CloudWatch.md) |
| Lab 08 | Jogo serverless com API e banco NoSQL | S3, API Gateway, Lambda, DynamoDB | [📄 PT](Lab%2008%20-%20Jogo%20da%20Mem%C3%B3ria/Lab%2008%20-%20Jogo%20da%20Memoria%20na%20Nuvem.md) \| [📄 EN](Lab%2008%20-%20Jogo%20da%20Mem%C3%B3ria/Lab%2008%20-%20Memory%20Game%20in%20the%20Cloud.md) |

---

## 🧪 Laboratórios

### 🔹 Lab 01 – Criando um Orçamento na AWS com Budget

Configurei um orçamento de custos de US$ 10 no **AWS Budgets** e defini um alerta automático por e-mail acionado ao atingir 10% do valor. Validei que a notificação chegou à caixa de entrada, colocando em prática o princípio de visibilidade financeira proativa no modelo de responsabilidade compartilhada.

![AWS Budgets](https://img.shields.io/badge/AWS-Budgets-FF9900?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white)

📄 [Português](Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget/Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget.md) | 📄 [English](Lab%2001%20-%20Criando%20um%20Orcamento%20na%20AWS%20com%20Budget/Lab%2001%20-%20AWS%20Budget%20Creation.md)

---

### 🔹 Lab 02 – Laboratório AWS Security Token Service (STS)

Criei uma role IAM com permissão `AmazonS3FullAccess`, assumi essa role via console e pelo **AWS CloudShell** com Python/Boto3, gerei credenciais temporárias via STS e simulei a expiração da sessão. Aprendi na prática como a política de confiança controla quem pode assumir a role e por que credenciais efêmeras reduzem o risco de vazamento.

![AWS STS](https://img.shields.io/badge/AWS-STS-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![AWS CloudShell](https://img.shields.io/badge/AWS-CloudShell-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29/Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29.md) | 📄 [English](Lab%2002%20-%20Laboratorio%20AWS%20Security%20Token%20Service%20%28STS%29/Lab%2002%20-%20AWS%20Security%20Token%20Service%20%28STS%29.md)

---

### 🔹 Lab 03 – Amazon S3: Básico, Avançado e Acesso a Logs

Habilitei o versionamento em um bucket S3, recuperei uma versão anterior de um objeto, criei uma regra de ciclo de vida para transição automática para o **Glacier Instant Retrieval** após 30 dias e ativei o log de acesso ao servidor em um bucket dedicado. O exercício consolidou como proteger dados, automatizar custos de armazenamento e manter rastreabilidade de acessos.

![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![S3 Glacier](https://img.shields.io/badge/S3-Glacier-569A31?style=flat-square&logo=amazons3&logoColor=white)

📄 [Português](Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs/Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs.md) | 📄 [English](Lab%2003%20-%20Amazon%20S3%20Basico%2C%20Avancado%20e%20Acesso%20a%20Logs/Lab%2003%20-%20Amazon%20S3%20Basic%2C%20Advanced%2C%20and%20Access%20Logs.md)

---

### 🔹 Lab 04 – Sistema de Arquivos Compartilhado com Amazon EFS e FileGator

Provisionei duas instâncias EC2 em Zonas de Disponibilidade distintas, criei um sistema de arquivos **Amazon EFS** e o montei via NFSv4 nas duas máquinas. Implantei o **FileGator** (gerenciador de arquivos web em PHP/Apache) como aplicação de validação e confirmei que um arquivo enviado por uma instância ficava imediatamente visível na outra, comprovando o compartilhamento de dados sem dependência do disco local.

![Amazon EFS](https://img.shields.io/badge/Amazon-EFS-569A31?style=flat-square&logo=amazonaws&logoColor=white) ![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS IAM](https://img.shields.io/badge/AWS-IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![AWS Systems Manager](https://img.shields.io/badge/AWS-Systems%20Manager-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator/Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator.md) | 📄 [English](Lab%2004%20-%20Sistema%20de%20Arquivos%20Compartilhado%20com%20Amazon%20EFS%20e%20FileGator/Lab%2004%20-%20Shared%20File%20System%20with%20Amazon%20EFS%20and%20FileGator.md)

---

### 🔹 Lab 05 – Auto Scaling e Elastic Load Balancer

Configurei um grupo de **Auto Scaling** integrado a um **Elastic Load Balancer**, definindo políticas de escalonamento baseadas em métricas de utilização. O lab cobriu o ciclo completo de elasticidade: provisionamento do launch template, associação ao load balancer, ajuste de capacidade mínima, desejada e máxima, e validação do balanceamento de tráfego entre instâncias.

![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2-Auto%20Scaling-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic-Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white)

📄 [Português](Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer/Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer.md) | 📄 [English](Lab%2005%20-%20Auto%20Scaling%20e%20Elastic%20Load%20Balancer/Lab%2005%20-%20Auto%20Scaling%20and%20Elastic%20Load%20Balancer.md)

---

### 🔹 Lab 06 – Notificações de Upload/Exclusão no S3 com SNS e SQS

Montei um pipeline de eventos usando o padrão **fan-out**: configurei um bucket S3 para publicar eventos de criação e remoção de objetos em um tópico **SNS**, que por sua vez entregou as mensagens tanto para o meu e-mail (via assinatura de e-mail confirmada) quanto para uma fila **SQS** com entrega de mensagem bruta. Ajustei as políticas de acesso baseadas em recurso de cada serviço e validei o fluxo de ponta a ponta com um upload real.

![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white) ![Amazon SQS](https://img.shields.io/badge/Amazon-SQS-E7157B?style=flat-square&logo=amazonsqs&logoColor=white)

📄 [Português](Lab%2006%20-%20Notifica%C3%A7%C3%B5es%20de%20UploadExclus%C3%A3o%20no%20S3%20com%20SNS%20e%20SQS/Lab%2006%20-%20Notificacoes%20de%20Upload%20e%20Exclusao%20no%20S3%20com%20SNS%20e%20SQS.md) | 📄 [English](Lab%2006%20-%20Notifica%C3%A7%C3%B5es%20de%20UploadExclus%C3%A3o%20no%20S3%20com%20SNS%20e%20SQS/Lab%2006%20-%20S3%20Upload%20and%20Delete%20Notifications%20with%20SNS%20and%20SQS.md)

---

### 🔹 Lab 07 – Monitoramento com CloudWatch

Provisionei uma instância EC2, instalei o `stress-ng` e gerei carga de CPU controlada para forçar um alarme no **Amazon CloudWatch**. Criei um tópico SNS, assinei meu e-mail e vinculei o tópico à ação do alarme no estado `ALARM`. Acompanhei a transição de estado em tempo real e confirmei o recebimento do alerta na caixa de entrada, fechando o ciclo completo de observabilidade.

![Amazon EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![Amazon SNS](https://img.shields.io/badge/Amazon-SNS-E7157B?style=flat-square&logo=amazonsns&logoColor=white)

📄 [Português](Lab%2007%20-%20Monitoramento%20com%20CloudWatch/Lab%2007%20-%20Monitoramento%20com%20CloudWatch.md) | 📄 [English](Lab%2007%20-%20Monitoramento%20com%20CloudWatch/Lab%2007%20-%20Monitoring%20with%20CloudWatch.md)

---

### 🔹 Lab 08 – Jogo da Memória na Nuvem

Publiquei um jogo da memória em produção na AWS com arquitetura totalmente serverless: hospeiei o frontend estático no **Amazon S3**, criei uma tabela no **DynamoDB** para guardar resultados de partidas, escrevi uma função **Lambda** em Python para a lógica de negócio e expus três endpoints REST no **API Gateway** com CORS habilitado. Conectei o jogo à API pelo `config.js`, joguei uma partida e validei que o resultado chegou à tabela.

![Amazon S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![Amazon API Gateway](https://img.shields.io/badge/Amazon-API%20Gateway-E7157B?style=flat-square&logo=amazonapigateway&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS-Lambda-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white)

📄 [Português](Lab%2008%20-%20Jogo%20da%20Mem%C3%B3ria/Lab%2008%20-%20Jogo%20da%20Memoria%20na%20Nuvem.md) | 📄 [English](Lab%2008%20-%20Jogo%20da%20Mem%C3%B3ria/Lab%2008%20-%20Memory%20Game%20in%20the%20Cloud.md)

---

## ☁️ Serviços Abordados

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

| Serviço | Labs em que aparece |
|---------|---------------------|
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

## 🧭 Navegação

- [⬅️ README principal](../README.md)
- [➡️ Optional Labs](../Optional%20Labs/README.md)

---

## 👤 Autor

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-lucaspimentabarretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto)
[![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Laboratórios realizados como parte do programa Escola da Nuvem, Turma C10 OUT – DPCN 19 🚀</p>
