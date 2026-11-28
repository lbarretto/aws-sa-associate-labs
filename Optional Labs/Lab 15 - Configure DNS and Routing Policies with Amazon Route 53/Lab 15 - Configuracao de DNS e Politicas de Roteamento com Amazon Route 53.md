<div align="center">

<h1>🧭 Lab 15 – Configuração de DNS e Políticas de Roteamento com Amazon Route 53</h1>

**Laboratório prático: zona hospedada privada, registros DNS, health checks e roteamento simples para um Application Load Balancer**

![Route 53](https://img.shields.io/badge/Amazon-Route%2053-8C4FFF?style=flat-square&logo=amazonroute53&logoColor=white) ![ELB](https://img.shields.io/badge/Elastic%20Load%20Balancing-ALB-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![CloudWatch](https://img.shields.io/badge/Amazon-CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Tema](https://img.shields.io/badge/Tema-DNS%20%26%20Roteamento-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2E7D32?style=flat-square)

![Objetivo](https://img.shields.io/badge/Objetivo-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Origem](https://img.shields.io/badge/Origem-Plataforma%20%E2%80%93%20AWS%20Skill%20Builder-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Idioma](https://img.shields.io/badge/Idioma-Portugu%C3%AAs%20(PT--BR)-2E7D32?style=flat-square)

</div>

---

## 📑 Sumário

- [📖 Sobre o Projeto](#-sobre-o-projeto)
- [🎯 Objetivos](#-objetivos)
- [🧩 Cenário](#-cenário)
- [🏗️ Arquitetura](#-arquitetura)
- [✅ Pré-requisitos](#-pré-requisitos)
- [📊 Resultado](#-resultado)
- [🔍 Validação](#-validação)
- [💡 Principais Aprendizados](#-principais-aprendizados)
- [☁️ Serviços Abordados](#️-serviços-abordados)
- [👤 Autor](#-autor)

---

## 📖 Sobre o Projeto

Neste laboratório, assumi o papel de engenheiro de rede de uma empresa fictícia que precisava de uma resolução de DNS interna, segura e confiável para a sua infraestrutura na AWS, sem expor os recursos privados à Internet pública. Para isso, criei uma zona hospedada privada no Amazon Route 53, cadastrei os registros dos servidores e usei várias ferramentas de linha de comando para entender, na prática, como cada nome é resolvido.

Depois, implementei dois tipos de health check: um baseado em alarme do CloudWatch, para monitorar um recurso privado, e outro que sonda diretamente um endpoint público. Fechei o laboratório com um registro de alias apontando para um Application Load Balancer, usando roteamento simples, e comparei o comportamento do DNS privado com o acesso público.

> 💬 *Uma zona hospedada privada só responde dentro das VPCs associadas a ela, e por isso o mesmo recurso pode ter um nome interno que o navegador comum nunca consegue resolver.*

---

## 🎯 Objetivos

1. 🔒 Criar e associar a uma VPC uma zona hospedada privada no Route 53 para gerenciar o DNS interno.
2. 🧪 Testar a conectividade e a acessibilidade do servidor web com ferramentas de rede e de DNS.
3. 📝 Configurar registros DNS para endpoints privados e públicos, usando registros A e registros de alias.
4. ❤️‍🩹 Implementar e comparar health checks para recursos privados (via CloudWatch) e públicos (via endpoint).
5. ⚖️ Configurar uma política de roteamento simples com avaliação de integridade para um Application Load Balancer.
6. 🔍 Entender por que nomes de uma zona privada não resolvem fora da VPC.

---

## 🧩 Cenário

A empresa queria nomes de domínio próprios para os seus recursos internos, mantendo-os fora do alcance da Internet. Ao mesmo tempo, precisava de monitoramento de integridade que funcionasse tanto para recursos privados, que o Route 53 não consegue sondar diretamente, quanto para endpoints públicos. O ambiente já veio com a VPC, o servidor web, o Application Load Balancer e o alarme do CloudWatch prontos, e meu trabalho concentrou-se no Route 53 e nos testes.

| Parâmetro | Valor |
|---|---|
| Região AWS | Não informada no roteiro (usei o valor `AWSRegion` fornecido pelo laboratório) |
| VPC associada | `Lab VPC` |
| Zona hospedada | `anycompany.internal` (privada), com a descrição "Private zone for internal resources" |
| Registro do servidor web | `www`, tipo A, TTL 300, apontando para o IP privado do servidor |
| Registro do balanceador | `alb`, tipo A com alias para o ALB `BirdWatchers-ALB`, roteamento simples |
| Avaliar integridade do destino | Sim, no registro de alias |
| Health check privado | `WebServer-Private-Health-Check`, baseado em alarme do CloudWatch |
| Alarme do CloudWatch | Monitora a CPU do servidor web, com limite de 60% (veja os Pontos para Conferência sobre o nome) |
| Status em estado INSUFICIENTE | Usar o último status conhecido |
| Health check público | `ALB-Health-Check`, tipo Endpoint, por nome de domínio, protocolo HTTP |
| Ferramentas de teste | `ping`, `nc`, `curl`, `nslookup` e `dig`, executadas na sessão CommandHost |
| Endereços IP | Fornecidos pelo laboratório (`WebServerPrivateIP` e `WebServerPublicIP`), por isso não os reproduzo |

---

## 🏗️ Arquitetura

```mermaid
flowchart LR
    NAV["🌍 Navegador na Internet"] -.->|"não resolve nomes privados"| PHZ
    NAV -->|"nome DNS público do ALB"| ALB

    subgraph VPC["☁️ Lab VPC"]
        CMD["💻 CommandHost<br/>ping, nc, curl, nslookup, dig"]
        PHZ["🧭 Route 53<br/>Zona hospedada privada<br/>anycompany.internal"]
        WWW["📝 Registro A: www<br/>TTL 300 → IP privado"]
        ALIAS["📝 Registro Alias: alb<br/>Roteamento simples<br/>Avaliar integridade: Sim"]
        WEB["🖥️ Servidor web EC2"]
        ALB["⚖️ BirdWatchers-ALB"]
        BACK["🖥️ Servidores de back-end<br/>sub-redes privadas"]

        CMD -->|"consulta DNS"| PHZ
        PHZ --> WWW --> WEB
        PHZ --> ALIAS --> ALB --> BACK
    end

    CW["📈 CloudWatch<br/>Alarme de CPU > 60%"] --> HC1["❤️ WebServer-Private-Health-Check"]
    HC1 -.->|"monitora"| WEB
    R53["🌐 Verificadores globais<br/>do Route 53"] --> HC2["❤️ ALB-Health-Check<br/>Endpoint HTTP"]
    HC2 -.->|"sonda"| ALB
```

Estruturei o diagrama separando o que acontece dentro e fora da VPC. Dentro dela, a sessão CommandHost consulta a zona hospedada privada `anycompany.internal`, que resolve o `www` para o IP privado do servidor web e o `alb` para o Application Load Balancer por meio de um registro de alias. Fora dela, o navegador comum só alcança o balanceador pelo nome DNS público que a AWS fornece, porque os resolvedores públicos não enxergam a zona privada. Para o monitoramento, o health check privado lê o estado de um alarme de CPU do CloudWatch, já que o Route 53 não sonda IPs privados, enquanto o health check público usa os verificadores globais do Route 53 para consultar o endpoint do ALB.

---

## ✅ Pré-requisitos

- 💻 Computador com Windows, macOS ou Linux e um navegador moderno, como Chrome ou Firefox.
- 🧠 Conceitos básicos de redes e de DNS.
- ☁️ Noções de Amazon VPC e Amazon EC2.
- ⌨️ Familiaridade básica com o terminal e com a linha de comando.
- 🔓 Navegador sem bloqueadores de pop-up ou script que impeçam o início do laboratório.

---

## 📊 Resultado

### 📸 Figura 1 – Servidor web respondendo pela URL do laboratório

Nesta etapa, abri no navegador a URL HTTP do servidor web fornecida pelo laboratório e confirmei que ele entregava conteúdo, o que me deu a referência para comparar depois com o acesso baseado em DNS.

<div align="center"><img src="docs/images/WebServerHTTPUrl_result_pt1.png" alt="Página Nature's Rainbow: A Symphony of Colors, com sete pássaros coloridos em um galho" width="800" /></div>

*Figura 1: Página servida pelo servidor web exibindo sete pássaros coloridos em um galho, sob o título "Nature's Rainbow: A Symphony of Colors".*

### 📸 Figura 2 – Segunda página servida durante os testes de acesso web

Durante os testes de acesso web, registrei também uma segunda página, diferente da primeira, o que mostra que havia mais de um conteúdo sendo entregue no ambiente.

<div align="center"><img src="docs/images/WebServerHTTPUrl_result_pt2.png" alt="Página Friends in the Rain, com cinco pássaros pequenos em um galho sob chuva" width="800" /></div>

*Figura 2: Página exibindo cinco pássaros pequenos em um galho sob a chuva, com o título "Friends in the Rain".*

### 💻 Comandos executados na sessão CommandHost

Reuni todos os comandos que executei na sessão CommandHost em três arquivos, que ficam na pasta `docs/code` do laboratório:

| Arquivo | Etapa relacionada | Link |
|---|---|---|
| Parte 1 | Teste de conectividade e do serviço HTTP do servidor web (`ping`, `nc` e `curl`) | [CommandHostSessionURL_pt1.txt](docs/code/CommandHostSessionURL_pt1.txt) |
| Parte 2 | Teste da resolução do registro `www` (`nslookup`, `dig` e `curl`) | [CommandHostSessionURL_pt2.txt](docs/code/CommandHostSessionURL_pt2.txt) |
| Parte 3 | Teste da resolução do registro `alb` (`nslookup` e `curl`) | [CommandHostSessionURL_pt3.txt](docs/code/CommandHostSessionURL_pt3.txt) |

### 🧪 Testes e ações realizadas

| Teste / Ação Realizada | Resultado Observado | Status |
|---|---|---|
| Criei a zona hospedada privada `anycompany.internal` e a associei à `Lab VPC` | A zona nasceu com os registros padrão NS e SOA | ✅ |
| Testei a conectividade interna com `ping` para o IP privado do servidor (parte 1) | O servidor respondeu dentro da VPC, conforme o esperado pelo roteiro | ✅ |
| Verifiquei a porta 80 do IP público com `nc` (parte 1) | A porta aceitou a conexão TCP | ✅ |
| Consultei os cabeçalhos HTTP do IP público com `curl` (parte 1) | O servidor respondeu com sucesso, conforme o roteiro | ✅ |
| Abri a URL HTTP do servidor web no navegador | A página carregou com o conteúdo do site (Figuras 1 e 2) | ✅ |
| Criei o registro A `www` com o IP privado do servidor e TTL 300 | O registro ficou cadastrado na zona privada | ✅ |
| Resolvi `www.anycompany.internal` com `nslookup`, `dig` e `curl` na CommandHost (parte 2) | O nome resolveu para o IP privado do servidor e o HTTP respondeu com sucesso | ✅ |
| Abri `www.anycompany.internal` no navegador | A página não carregou e o navegador acusou que o nome não pôde ser resolvido, como esperado para uma zona privada | ✅ |
| Criei o health check `WebServer-Private-Health-Check` a partir do alarme de CPU do CloudWatch | O health check foi criado e passou a acompanhar o alarme | ✅ |
| Explorei as guias Métricas, Alarmes, Verificadores de integridade e Tags do health check | Consegui ver o status, os gráficos e a lista de verificadores globais | ✅ |
| Criei o registro de alias `alb` para o `BirdWatchers-ALB`, com roteamento simples e avaliação de integridade ativada | O registro ficou disponível na zona privada | ✅ |
| Criei o health check `ALB-Health-Check` como Endpoint HTTP, por nome de domínio | O Route 53 começou a sondar o endpoint a partir de vários locais | ✅ |
| Resolvi `alb.anycompany.internal` com `nslookup` e `curl` na CommandHost (parte 3) | O nome resolveu para os endereços do ALB e o HTTP respondeu com sucesso | ✅ |
| Abri o nome DNS público do ALB no navegador e atualizei a página várias vezes | O conteúdo alternou entre páginas diferentes, mostrando o balanceamento entre os servidores de back-end | ✅ |
| Abri `alb.anycompany.internal` no navegador | A página não carregou, porque o navegador não enxerga a zona privada | ✅ |

> 📷 *[Imagem pendente: Envie o print da zona hospedada privada `anycompany.internal` com os registros `www` e `alb` para atualização]*

> 📷 *[Imagem pendente: Envie o print do status dos health checks `WebServer-Private-Health-Check` e `ALB-Health-Check` para atualização]*

> 📷 *[Imagem pendente: Envie o print do acesso pelo nome DNS público do ALB para atualização]*

---

## 🔍 Validação

| Status | Item Testado | Resultado Observado |
|---|---|---|
| ✅ | Zona hospedada privada | `anycompany.internal` criada e associada à `Lab VPC` |
| ✅ | Conectividade com o servidor web | Resposta pela rede interna (IP privado) e pela porta 80 (IP público) |
| ✅ | Serviço HTTP do servidor web | Conteúdo entregue pela URL do laboratório (Figuras 1 e 2) |
| ✅ | Resolução interna do registro `www` | Resolução correta para o IP privado dentro da VPC |
| ✅ | Isolamento do DNS privado | Navegador fora da VPC não resolveu `www` nem `alb` |
| ✅ | Health check de recurso privado | Criado a partir do alarme do CloudWatch e monitorado no console |
| ✅ | Health check de endpoint público | `ALB-Health-Check` sondando o ALB pelos verificadores globais |
| ✅ | Registro de alias e balanceamento | `alb` resolveu para o ALB e o acesso público alternou entre os back-ends |

---

## 💡 Principais Aprendizados

- 🔒 **Aprendi na prática que** uma zona hospedada privada só responde dentro das VPCs associadas a ela, e isso explica por que o navegador fora da VPC não resolveu os nomes `www` e `alb`.
- 🧭 **Compreendi a importância de** usar nomes internos personalizados, como `anycompany.internal`, para ter descoberta de serviços sem precisar comprar um domínio público.
- 🛠️ **Entendi que** cada ferramenta tem seu papel no diagnóstico: `nslookup` para a checagem rápida, `dig` para o detalhe da resposta DNS e `curl` para validar a resposta da aplicação.
- ❤️‍🩹 **Analisei os impactos de** escolher o tipo certo de health check: o padrão do Route 53 só sonda endpoints públicos, enquanto o baseado em alarme do CloudWatch permite acompanhar recursos privados sem expô-los.
- 🔗 **Percebi que** o registro de alias aponta direto para recursos da AWS, acompanha mudanças de IP automaticamente e permite avaliar a integridade do destino, algo que um CNAME comum não oferece.
- ⏱️ **Vi na prática o efeito do** TTL: valores baixos propagam mudanças mais rápido, mas aumentam o volume de consultas, e por isso faz sentido usá-los em testes e subir o valor em produção.
- 🧠 **Relevância para a prova:** o SAA-C03 cobra a diferença entre zonas hospedadas públicas e privadas, o uso de registros de alias para ALB e outros recursos da AWS, os tipos de health check do Route 53 (endpoint, alarme do CloudWatch e health checks calculados) e a escolha da política de roteamento adequada para disponibilidade e resiliência.

---

## ☁️ Serviços Abordados

![Route 53](https://img.shields.io/badge/Amazon%20Route%2053-8C4FFF?style=flat-square&logo=amazonroute53&logoColor=white) ![ELB](https://img.shields.io/badge/Elastic%20Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![VPC](https://img.shields.io/badge/Amazon%20VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon%20EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)

| Serviço | Papel no Laboratório |
|---|---|
| Amazon Route 53 | Hospedou a zona privada `anycompany.internal`, os registros A e de alias e os health checks |
| Elastic Load Balancing (ALB) | Recebeu o tráfego do registro de alias e distribuiu as requisições entre os servidores de back-end |
| Amazon VPC | Forneceu a rede da `Lab VPC`, associada à zona hospedada privada |
| Amazon CloudWatch | Forneceu o alarme de CPU que alimentou o health check do recurso privado |
| Amazon EC2 | Executou o servidor web que testei |

---

## 👤 Autor

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Laboratório opcional realizado na plataforma AWS Skill Builder 🚀</p>
