<div align="center">

<h1>🌐 Solução de Problemas de Acessibilidade de Site atrás de um Load Balancer</h1>

**Laboratório prático: diagnóstico e correção de um Application Load Balancer com site inacessível e ponto único de falha**

![ELB](https://img.shields.io/badge/Elastic%20Load%20Balancing-ALB-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![VPC](https://img.shields.io/badge/Amazon-VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![Tema](https://img.shields.io/badge/Tema-Networking%20%26%20Alta%20Disponibilidade-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2E7D32?style=flat-square)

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

Neste laboratório, assumi o papel de quem recebe um chamado clássico: um site hospedado em duas instâncias EC2, protegidas em sub-redes privadas atrás de um Application Load Balancer, simplesmente não respondia pela Internet. Meu trabalho foi investigar o ambiente já provisionado, encontrar cada configuração incorreta e corrigi-la sem criar nenhum recurso novo, usando apenas o que já existia.

Depois de restabelecer o acesso, parti para a segunda parte do desafio: provar que a solução resistia à queda de uma das instâncias. Parei um dos servidores de propósito, observei o comportamento e ajustei a arquitetura até que o site continuasse no ar com apenas uma instância ativa.

> 💬 *A solução de problemas em ambientes com balanceador de carga é uma varredura em camadas: listener, grupo de segurança, grupo de destino e health checks precisam estar alinhados, e uma única peça fora do lugar derruba o acesso.*

---

## 🎯 Objetivos

1. 🔎 Examinar a configuração atual do Application Load Balancer e das instâncias EC2 que hospedam o site.
2. 🛠️ Identificar as configurações incorretas que impediam o acesso ao site pelo DNS do balanceador.
3. 🔌 Corrigir a porta do listener para que ela coincidisse com a porta em que o serviço HTTP escuta.
4. 🔐 Ajustar as regras de entrada do grupo de segurança dos servidores seguindo o princípio do menor privilégio.
5. ♻️ Eliminar o ponto único de falha e validar a alta disponibilidade simulando a queda de uma instância.
6. ✔️ Confirmar o balanceamento entre as duas instâncias por meio do health check do grupo de destino.

---

## 🧩 Cenário

O ambiente já veio montado, com uma VPC contendo duas sub-redes públicas e duas privadas, distribuídas em duas Zonas de Disponibilidade. O ALB ficava nas sub-redes públicas e os servidores web nas privadas. As tabelas de rotas, o Internet Gateway e o NAT Gateway estavam corretos, então o problema estava concentrado nas camadas do balanceador, da segurança e dos destinos. Também parti da premissa, dada pelo roteiro, de que o serviço HTTP e os arquivos do site estavam íntegros e escutando na porta TCP 80.

| Parâmetro | Valor |
|---|---|
| Região AWS | Não informada no roteiro (mantive a região padrão do laboratório) |
| VPC | `Lab-VPC` |
| Sub-redes públicas | `Public-Subnet-1` e `Public-Subnet-2` |
| Sub-redes privadas | `Private-Subnet-1` e `Private-Subnet-2` |
| Blocos CIDR | Não informados no roteiro |
| Gateways | 1 Internet Gateway e 1 NAT Gateway (em `Public-Subnet-1`) |
| Balanceador de carga | Application Load Balancer `Lab-lb`, voltado para a Internet |
| Instâncias EC2 | `WebServer-1` e `WebServer-2`, uma em cada sub-rede privada |
| Grupo de destino | `Lab-WebServer-TargetGroup` |
| Grupo de segurança do ALB | `ALB-SG` |
| Grupo de segurança dos servidores | `WebServer-SG` |
| Porta do serviço web | HTTP, TCP 80 |
| Listener antes da correção | HTTP:8080 (incorreto) |
| Listener após a correção | HTTP:80 |
| Duração estimada | Cerca de 60 minutos |

---

## 🏗️ Arquitetura

```mermaid
flowchart LR
    U["👤 Usuário"] --> I["🌍 Internet"]
    I --> IGW["🚪 Internet Gateway"]
    IGW --> ALB["⚖️ Application Load Balancer<br/>Lab-lb<br/>Listener HTTP:80"]

    subgraph VPC["☁️ Lab-VPC"]
        subgraph AZ1["📍 Zona de Disponibilidade 1"]
            PUB1["🟢 Public-Subnet-1<br/>ENI do ALB + NAT GW"]
            PRIV1["🔒 Private-Subnet-1<br/>🖥️ WebServer-1"]
        end
        subgraph AZ2["📍 Zona de Disponibilidade 2"]
            PUB2["🟢 Public-Subnet-2<br/>ENI do ALB"]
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

Estruturei o fluxo seguindo o caminho de uma requisição: o usuário chega pela Internet ao Internet Gateway, que entrega o tráfego ao ALB. O listener recebe a conexão na porta 80, e o ALB, por meio das interfaces de rede nas duas sub-redes públicas, encaminha a requisição às instâncias registradas no grupo de destino, que ficam isoladas nas sub-redes privadas. Os servidores só aceitam tráfego HTTP vindo do grupo de segurança `ALB-SG`, e não de qualquer origem, o que mantém a exposição mínima. O grupo de destino monitora a saúde de cada instância e só envia tráfego para as que estão íntegras, e é isso que sustenta a alta disponibilidade entre as duas Zonas de Disponibilidade.

---

## ✅ Pré-requisitos

- 🧠 Navegação básica pelo Console de Gerenciamento da AWS.
- ⚖️ Noções de Elastic Load Balancing (listeners, regras e grupos de destino).
- 🌐 Conhecimentos básicos de Amazon VPC (sub-redes, rotas e grupos de segurança).
- 🖥️ Familiaridade com Amazon EC2.
- 🔓 Navegador sem bloqueadores de pop-up ou script que impeçam o início do laboratório.

---

## 📊 Resultado

Como este laboratório não utiliza capturas de tela, registrei abaixo cada teste e ação que realizei, com o que observei em cada etapa.

| Teste / Ação Realizada | Resultado Observado | Status |
|---|---|---|
| Acessei o DNS do ALB pelo navegador antes de qualquer correção | A página não carregou e o navegador acusou falha de conexão, confirmando o problema | ✅ |
| Inspecionei o listener do `Lab-lb` | Encontrei o listener em HTTP:8080, enquanto os servidores respondiam na porta 80 | ✅ |
| Alterei o listener de HTTP:8080 para HTTP:80 | O console confirmou a modificação com sucesso | ✅ |
| Revisei as regras do `ALB-SG` | A entrada permitia HTTP 80 de qualquer origem e a saída liberava HTTP para o `WebServer-SG`, sem falhas aparentes | ✅ |
| Revisei as regras do `WebServer-SG` | Não havia nenhuma regra de entrada; as de saída estavam adequadas | ✅ |
| Confirmei que as duas instâncias compartilham o mesmo `WebServer-SG` | `WebServer-1` e `WebServer-2` usavam o mesmo grupo, então uma correção cobriria ambas | ✅ |
| Adicionei regra de entrada HTTP (porta 80) com origem no `ALB-SG` | O console confirmou a atualização das regras de entrada | ✅ |
| Acessei novamente o DNS do ALB | O site carregou exibindo o nome e o ID do `WebServer-1` (após 1 a 2 minutos para a instância ficar íntegra) | ✅ |
| Parei o `WebServer-1` e acessei o DNS do ALB | O site ficou inacessível, evidenciando o ponto único de falha | ✅ |
| Garanti que `WebServer-1` e `WebServer-2` estivessem registrados no `Lab-WebServer-TargetGroup` | O grupo de destino passou a contar com as duas instâncias, eliminando a dependência de uma só | ✅ |
| Acessei o DNS do ALB com o `WebServer-1` ainda parado | O site carregou exibindo o nome e o ID do `WebServer-2` | ✅ |
| Iniciei o `WebServer-1` e consultei a aba Alvos do grupo de destino | As duas instâncias apareceram como Healthy | ✅ |
| Atualizei a página várias vezes no navegador | O conteúdo alternou entre `WebServer-1` e `WebServer-2`, confirmando o balanceamento | ✅ |

---

## 🔍 Validação

| Status | Item Testado | Resultado Observado |
|---|---|---|
| ✅ | Porta do listener do ALB | Corrigida para HTTP:80, alinhada à porta do serviço web |
| ✅ | Regras do `ALB-SG` | Entrada HTTP 80 e saída HTTP para o `WebServer-SG` já estavam corretas |
| ✅ | Regras de entrada do `WebServer-SG` | HTTP 80 liberado somente a partir do `ALB-SG` |
| ✅ | Acesso pelo DNS do ALB | Site respondendo pela Internet após as correções |
| ✅ | Queda do `WebServer-1` | Site continuou acessível servido pelo `WebServer-2` |
| ✅ | Saúde dos alvos | Ambas as instâncias em estado Healthy no grupo de destino |
| ✅ | Distribuição de tráfego | Respostas alternando entre `WebServer-1` e `WebServer-2` |

---

## 💡 Principais Aprendizados

- 🔌 **Aprendi na prática que** o listener precisa usar a mesma porta em que a aplicação escuta; um simples 8080 no lugar do 80 foi suficiente para tirar o site do ar.
- 🔐 **Compreendi a importância de** referenciar um grupo de segurança como origem, em vez de abrir o tráfego para toda a Internet, o que mantém as instâncias privadas e protegidas.
- 🧭 **Entendi que** um grupo de segurança sem regras de entrada bloqueia todo o tráfego recebido, mesmo com listener e rotas corretos.
- 🪜 **Analisei os impactos de** investigar em camadas (listener, security groups, NACLs, tabelas de rotas e grupo de destino), o que evita perder tempo mexendo no lugar errado.
- ♻️ **Validei que** ter instâncias em mais de uma Zona de Disponibilidade só gera alta disponibilidade quando todas elas estão registradas e íntegras no grupo de destino.
- ❤️‍🩹 **Percebi que** os health checks do grupo de destino determinam para onde o ALB envia tráfego, e podem levar de um a dois minutos para refletir o estado real de uma instância.
- 🧠 **Relevância para a prova:** o SAA-C03 cobra com frequência cenários de troubleshooting com ALB, como incompatibilidade entre listener e porta do destino, uso de security group como origem para isolar instâncias privadas, e design resiliente com Multi-AZ e health checks para eliminar pontos únicos de falha.

---

## ☁️ Serviços Abordados

![ELB](https://img.shields.io/badge/Elastic%20Load%20Balancing-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![VPC](https://img.shields.io/badge/Amazon%20VPC-8C4FFF?style=flat-square&logo=amazonaws&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon%20EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white)

| Serviço | Papel no Laboratório |
|---|---|
| Elastic Load Balancing (ALB) | Recebeu o tráfego da Internet pelo listener e o distribuiu entre as instâncias registradas no grupo de destino |
| Amazon VPC | Forneceu a rede (sub-redes públicas e privadas, rotas, Internet Gateway e NAT Gateway) e os grupos de segurança que controlam o tráfego |
| Amazon EC2 | Hospedou o site nas instâncias `WebServer-1` e `WebServer-2`, em sub-redes privadas de duas Zonas de Disponibilidade |

---

## 👤 Autor

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Laboratório opcional realizado na plataforma AWS Skill Builder 🚀</p>
