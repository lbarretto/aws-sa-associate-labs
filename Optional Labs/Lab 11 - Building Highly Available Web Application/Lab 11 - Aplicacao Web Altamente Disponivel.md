<div align="center">

<h1>🛡️ Aplicação Web Altamente Disponível</h1>

**Laboratório prático: WordPress multi-AZ com Aurora, EFS, Application Load Balancer, Auto Scaling e teste de caos com AWS FIS**

![AWS CloudFormation](https://img.shields.io/badge/AWS%20CloudFormation-IaC-E7157B?style=flat-square&logo=awscloudformation&logoColor=white) ![Amazon Aurora](https://img.shields.io/badge/Amazon%20Aurora-Database-3B48CC?style=flat-square&logo=amazonrds&logoColor=white) ![Amazon ElastiCache](https://img.shields.io/badge/Amazon%20ElastiCache-Cache-3B48CC?style=flat-square) ![Amazon EFS](https://img.shields.io/badge/Amazon%20EFS-Storage-569A31?style=flat-square) ![Application Load Balancer](https://img.shields.io/badge/Application%20Load%20Balancer-Networking-8C4FFF?style=flat-square) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2%20Auto%20Scaling-Compute-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![AWS FIS](https://img.shields.io/badge/AWS%20FIS-Chaos%20Engineering-E7157B?style=flat-square) ![Tema](https://img.shields.io/badge/Tema-Alta%20Disponibilidade-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2E7D32?style=flat-square)

![Objetivo](https://img.shields.io/badge/Objetivo-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Origem](https://img.shields.io/badge/Origem-Plataforma%20%E2%80%93%20AWS%20Skill%20Builder-232F3E?style=flat-square) ![Idioma](https://img.shields.io/badge/Idioma-Portugu%C3%AAs%20(PT--BR)-2E7D32?style=flat-square)

</div>

---

## 📑 Sumário

- [📖 Sobre o Projeto](#-sobre-o-projeto)
- [🎯 Objetivos](#-objetivos)
- [🧩 Cenário](#-cenário)
- [🏗️ Arquitetura](#%EF%B8%8F-arquitetura)
- [✅ Pré-requisitos](#-pré-requisitos)
- [📊 Resultado](#-resultado)
- [🔍 Validação](#-validação)
- [💡 Principais Aprendizados](#-principais-aprendizados)
- [☁️ Serviços Abordados](#%EF%B8%8F-serviços-abordados)
- [👤 Autor](#-autor)

---

## 📖 Sobre o Projeto

Neste laboratório, eu montei uma aplicação WordPress pensada para continuar no ar mesmo se uma Zona de Disponibilidade inteira falhar. Comecei pela rede, provisionada com o AWS CloudFormation, e depois construí cada camada da aplicação separadamente: banco de dados Aurora em duas AZs, cache Memcached, sistema de arquivos compartilhado no EFS, balanceador de carga e um grupo de Auto Scaling que sobe os servidores a partir de um modelo de execução.

No fim, em vez de apenas afirmar que a arquitetura era resiliente, eu testei essa hipótese: usei o AWS Fault Injection Simulator para terminar as instâncias de uma AZ e observei o site continuar respondendo enquanto o Auto Scaling recompunha a capacidade.

> 💬 *Aprendi na prática que alta disponibilidade não é um recurso único: ela vem da combinação de camadas redundantes em mais de uma AZ, e só se prova de verdade quando eu provoco a falha.*

---

## 🎯 Objetivos

1. 🧱 Provisionar a rede da aplicação com um modelo do CloudFormation.
2. 🗄️ Criar um cluster Amazon Aurora compatível com MySQL com réplica em outra AZ.
3. ⚡ Criar um cluster Amazon ElastiCache para Memcached com dois nós.
4. 📂 Criar um sistema de arquivos Amazon EFS com destinos de montagem em duas AZs.
5. ⚖️ Criar um grupo de destino e um Application Load Balancer voltado para a internet.
6. 🖥️ Gerar um modelo de execução do WordPress com outro modelo do CloudFormation.
7. 📈 Criar um grupo de Auto Scaling com política de rastreamento de destino e acessar o WordPress pelo balanceador.
8. 💥 Validar a alta disponibilidade com um experimento de caos no AWS Fault Injection Simulator.

---

## 🧩 Cenário

Eu precisava entregar uma aplicação WordPress que tolerasse a perda de uma Zona de Disponibilidade sem indisponibilidade percebida pelo usuário. A hipótese que testei foi: se uma AZ tiver uma interrupção e as instâncias dela pararem, o balanceador envia o tráfego para a outra AZ e o Auto Scaling inicia novas instâncias para manter a capacidade.

| Parâmetro | Valor |
|---|---|
| Plataforma | AWS Skill Builder (SPL-TF-200-CPHAWA-1) |
| Região AWS | US West (Oregon) – `us-west-2`, conforme os exemplos do roteiro (região não alterada) |
| Pilha de rede | `VPCStack` (modelo `Task1TemplateUrl`) |
| VPC | `LabVPC`, com sub-redes públicas (`PublicSubnet1` e `PublicSubnet2`) e de aplicação (`AppSubnet1` e `AppSubnet2`) |
| Banco de dados | Aurora MySQL, cluster `MyDBCluster`, classe `db.t3.medium`, gravador e réplica em AZs diferentes |
| Banco inicial / usuário | `WPDatabase` / `admin` |
| Cache | ElastiCache Memcached `MyWPCache`, `cache.t3.micro`, 2 nós |
| Sistema de arquivos | EFS `myWPEFS`, com destinos de montagem em `AppSubnet1` e `AppSubnet2` |
| Grupo de destino | `myWPTargetGroup`, health check em `/wp-login.php` |
| Balanceador | `myWPAppALB`, listener HTTP 80, em `PublicSubnet1` e `PublicSubnet2` |
| Modelo de execução | `LabLaunchTemplate`, criado pela pilha `WPLaunchConfigStack` (`t3.medium`) |
| Auto Scaling | `WP-ASG`: desejado 2, mínimo 2, máximo 4, nas sub-redes `AppSubnet1` e `AppSubnet2` |
| Administrador do WordPress | `wpadmin` |
| Experimento de caos | `TerminateInstancesinAZ`, que termina as instâncias `wp-ha-app` da AZ terminada em "a" |

---

## 🏗️ Arquitetura

```mermaid
flowchart LR
    USR["👤 Usuários"] -- "HTTP 80" --> ALB["⚖️ Application Load Balancer<br/>myWPAppALB<br/>PublicSubnet1 e PublicSubnet2"]
    ALB --> TG["🎯 Grupo de destino<br/>myWPTargetGroup<br/>health check /wp-login.php"]
    TG --> ASG["📈 Auto Scaling WP-ASG<br/>mín 2 · desejado 2 · máx 4<br/>AppSubnet1 e AppSubnet2"]
    ASG --> EC2["🖥️ Instâncias EC2 com WordPress<br/>t3.medium · LabLaunchTemplate"]
    EC2 -- "porta 3306" --> DB["🗄️ Aurora MySQL<br/>MyDBCluster<br/>gravador + réplica em outra AZ"]
    EC2 -- "NFS" --> EFS["📂 Amazon EFS<br/>myWPEFS<br/>destinos de montagem em 2 AZs"]
    DB -.-> CACHE["⚡ ElastiCache Memcached<br/>MyWPCache · 2 nós"]
    CFN["🧱 CloudFormation<br/>VPCStack e WPLaunchConfigStack"] -. "rede e modelo de execução" .-> ASG
    FIS["💥 AWS FIS<br/>TerminateInstancesinAZ"] -. "termina instâncias da AZ a" .-> EC2
```

Eu estruturei a arquitetura em camadas, cada uma redundante em duas AZs. O usuário entra pelo Application Load Balancer, que fica nas sub-redes públicas e encaminha o tráfego ao grupo de destino. O grupo de Auto Scaling mantém entre duas e quatro instâncias WordPress nas sub-redes de aplicação, criadas a partir do modelo de execução. As instâncias gravam no cluster Aurora, que tem réplica em outra AZ, e compartilham os arquivos do site pelo EFS, o que permite que qualquer instância atenda qualquer requisição. A camada de cache foi provisionada ao lado do banco de dados. As linhas pontilhadas mostram o papel do CloudFormation, que criou a rede e o modelo de execução, e do FIS, que injeta a falha derrubando as instâncias de uma AZ.

---

## ✅ Pré-requisitos

- Acesso ao laboratório SPL-TF-200-CPHAWA-1 na plataforma AWS Skill Builder (iniciado com *Start Lab* e aberto com *Open Console*).
- Os valores `Task1TemplateUrl`, `Task6TemplateUrl` e `LabPassword`, exibidos no painel do próprio laboratório.
- Um editor de texto para guardar o endpoint do gravador, o usuário e o nome do banco, o ID do EFS e o DNS do balanceador.
- Um endereço de e-mail válido para o administrador do WordPress.
- Uso restrito aos serviços liberados pelo ambiente.

---

## 📊 Resultado

Eu documentei este laboratório com base nos pontos de verificação do próprio roteiro, já que não anexei capturas de tela. Cada seção abaixo mostra o que configurei e o resultado esperado e confirmado no checkpoint da tarefa.

### 1. Rede com CloudFormation

Criei a pilha `VPCStack` apontando para o modelo `Task1TemplateUrl`, com os parâmetros padrão, e aguardei o status `CREATE_COMPLETE` (até 5 minutos). Depois percorri as guias Recursos, Eventos e Saídas: o CloudFormation define sozinho a ordem de criação (a VPC antes das sub-redes, por exemplo) e as Saídas guardam valores úteis para as tarefas seguintes. O roteiro não lista os recursos da pilha, mas as tarefas posteriores usam a `LabVPC`, as sub-redes públicas e de aplicação, os grupos de sub-redes do banco e do cache e os grupos de segurança de cada camada, todos já existentes neste ponto.

### 2. Banco de dados Amazon Aurora

Criei o cluster pela configuração completa, escolhendo o mecanismo Aurora compatível com MySQL e o modelo Produção:

| Configuração | Valor |
|---|---|
| Tipo de cluster | Provisionado, classes *burstable*, `db.t3.medium` |
| Identificador / usuário | `MyDBCluster` / `admin` (credenciais autogerenciadas, senha `LabPassword`) |
| Multi-AZ | Criar réplica do Aurora em outra AZ |
| Rede | `LabVPC`, grupo de sub-redes `labdbsubnetgroup`, acesso público **Não** |
| Grupo de segurança | Apenas o `RDSSecurityGroup` (removi o padrão) |
| Porta | `3306` |
| Monitoramento avançado | Desabilitado |
| Banco inicial | `WPDatabase` |
| Criptografia | Chave do KMS de propriedade da AWS (SSE-RDS) |
| Upgrade secundário automático | Desabilitado |
| Proteção contra exclusão | Desabilitada |

O cluster ficou com duas instâncias, cada uma em uma AZ diferente, e levou até 5 minutos para ficar disponível. Em seguida guardei os metadados que a Tarefa 6 exigiria: o endpoint da instância gravadora, o nome do usuário mestre e o nome do banco inicial (lido na configuração da instância gravadora).

### 3. Cache Amazon ElastiCache para Memcached

Criei um cluster baseado em nós, chamado `MyWPCache`, com `cache.t3.micro` e 2 nós, usando o grupo de sub-redes existente `cachesubnetgroup` e o `ElastiCacheSecurityGroup`. O console confirmou a criação do cluster. O objetivo dessa camada é guardar consultas frequentes, melhorar o tempo de resposta HTTP e aliviar o banco de dados.

### 4. Sistema de arquivos Amazon EFS

Criei o sistema de arquivos `myWPEFS` pela opção Personalizar, com backups automáticos desabilitados e a tag `Name = myWPEFS`. Na rede, escolhi a `LabVPC` e criei dois destinos de montagem, um na AZ terminada em "a" com `AppSubnet1` e outro na AZ terminada em "b" com `AppSubnet2`, ambos com o `EFSMountTargetSecurityGroup` no lugar do grupo padrão. Pulei a política do sistema de arquivos, que não é necessária no laboratório. Quando o estado ficou *Available*, copiei o ID do sistema de arquivos (formato `fs-xxxxxxxx`).

### 5. Grupo de destino e Application Load Balancer

Primeiro criei o grupo de destino do tipo Instâncias e, depois, o balanceador:

| Recurso | Configuração |
|---|---|
| Grupo de destino | `myWPTargetGroup`, tipo Instâncias, `LabVPC` |
| Health check | Caminho `/wp-login.php`; limite íntegro 2, limite não íntegro 10, tempo limite 50 s, intervalo 60 s |
| Balanceador | `myWPAppALB` (Application Load Balancer), `LabVPC` |
| Sub-redes | `PublicSubnet1` e `PublicSubnet2`, uma em cada AZ |
| Grupo de segurança | `AppInstanceSecurityGroup` (removi o padrão) |
| Listener | HTTP:80, encaminhando para `myWPTargetGroup` |

O grupo de destino ficou sem destinos registrados, porque quem os registra é o Auto Scaling mais adiante. O balanceador passou de *Provisioning* para *Active* depois de alguns minutos, e eu copiei o nome DNS dele.

### 6. Modelo de execução com CloudFormation

Criei a pilha `WPLaunchConfigStack` com o modelo `Task6TemplateUrl`. Ela implanta os dados de usuário do WordPress em um modelo de execução do EC2, já com os pontos de montagem do EFS e as configurações do Aurora. Os parâmetros que preenchi foram:

| Parâmetro | O que informei |
|---|---|
| Nome do banco de dados | `WPDatabase` (o banco inicial, e não o nome do cluster) |
| Endpoint do banco de dados | Endpoint do gravador copiado na Tarefa 2 |
| Usuário e senha do banco | Usuário mestre copiado na Tarefa 2 e `LabPassword` |
| Administrador do WordPress | Usuário `wpadmin`, senha `LabPassword` e um e-mail válido |
| Tipo de instância | `t3.medium` (padrão) |
| `ALBDnsName` | DNS do balanceador copiado na Tarefa 5 |
| `LatestAmiId` | Valor padrão |
| `WPElasticFileSystemID` | ID do EFS copiado na Tarefa 4 |

A pilha chegou a `CREATE_COMPLETE` em até 5 minutos, e a guia Recursos listou o que foi criado, incluindo o `LabLaunchTemplate` usado na tarefa seguinte.

### 7. Auto Scaling e acesso ao WordPress

Criei o grupo `WP-ASG` a partir do modelo `LabLaunchTemplate`, na `LabVPC`, nas sub-redes `AppSubnet1` e `AppSubnet2`. Anexei o grupo ao balanceador existente, escolhendo o grupo de destino `myWPTargetGroup`, e ativei as verificações de integridade do Elastic Load Balancing com o período de tolerância padrão de 300 segundos.

| Configuração | Valor |
|---|---|
| Capacidade desejada / mínima / máxima | 2 / 2 / 4 |
| Escalabilidade automática | Política de rastreamento de destino |
| Métricas do grupo | Coleta ativada no CloudWatch |
| Tag | `Name = wp-ha-app` |

Conferi a atividade do grupo: duas instâncias EC2 foram iniciadas e chegaram ao ciclo de vida `InService`. No grupo de destino, os destinos passaram a **Íntegro** em até 5 minutos. Para acessar a aplicação, peguei o nome DNS do balanceador e acrescentei `/wp-login.php`, abri a URL no navegador e entrei com o usuário `wpadmin` e a `LabPassword`. O painel de administração do WordPress foi exibido, e deixei essa aba aberta para o teste final.

### 8. Teste de caos com o AWS Fault Injection Simulator

Antes de rodar o experimento, formulei a hipótese: se uma AZ sair do ar, o site continua disponível, o balanceador manda o tráfego para a outra AZ e o Auto Scaling repõe as instâncias. Criei então o modelo de experimento `TerminateInstancesinAZ`:

| Configuração | Valor |
|---|---|
| Descrição | `Terminate instances in an AZ to simulate AZ outage` |
| Escopo | Esta conta da AWS |
| Ação | `TerminateInstances` (`aws:ec2:terminate-instances`) |
| Destino por tag | `Name = wp-ha-app` |
| Filtro 1 | `Placement.AvailabilityZone` = região + "a" (`us-west-2a`) |
| Filtro 2 | `State.Name` = `running` |
| Perfil do IAM | `FISRole`, já existente |
| Condição de parada | Nenhuma (confirmei digitando `create`) |

Iniciei o experimento digitando `start` na confirmação e esperei o status mudar para *Completed*. Depois atualizei a aba do WordPress e o site continuou carregando normalmente. No grupo `WP-ASG`, a guia Atividade mostrou a instância da AZ terminada em "a" saindo de serviço e novas instâncias sendo iniciadas para compensar a capacidade perdida. A detecção pelo health check pode levar alguns minutos, então atualizei a lista até ver a mudança. A aplicação se recuperou da simulação de falha da AZ e voltou à capacidade desejada em poucos minutos.

---

## 🔍 Validação

| Status | Item Testado | Resultado Observado |
|---|---|---|
| ✅ | Rede provisionada | `VPCStack` em `CREATE_COMPLETE`, com recursos, eventos e saídas revisados |
| ✅ | Aurora multi-AZ | Cluster `MyDBCluster` disponível com duas instâncias em AZs diferentes |
| ✅ | ElastiCache | Cluster `MyWPCache` com 2 nós criado com sucesso |
| ✅ | EFS compartilhado | `myWPEFS` com estado *Available* e destinos de montagem em duas AZs |
| ✅ | Grupo de destino | `myWPTargetGroup` criado com health check em `/wp-login.php` |
| ✅ | Application Load Balancer | `myWPAppALB` com estado *Active* e nome DNS obtido |
| ✅ | Modelo de execução | `WPLaunchConfigStack` em `CREATE_COMPLETE` com o `LabLaunchTemplate` |
| ✅ | Auto Scaling | `WP-ASG` com 2 instâncias em `InService` |
| ✅ | Saúde dos destinos | Instâncias do grupo de destino com status **Íntegro** |
| ✅ | Aplicação WordPress | Página `/wp-login.php` acessível pelo DNS do balanceador e login com `wpadmin` concluído |
| ✅ | Experimento do FIS | Experimento `TerminateInstancesinAZ` iniciado e com status *Completed* |
| ✅ | Resiliência a falha de AZ | Site continuou carregando e o Auto Scaling repôs as instâncias da AZ afetada |

---

## 💡 Principais Aprendizados

- 🧱 **Aprendi na prática a arquitetura em camadas multi-AZ:** balanceador, servidores, banco e armazenamento compartilhado foram distribuídos em duas AZs, de modo que a perda de uma não derruba a aplicação.
- 🗄️ **Compreendi o Aurora com réplica em outra AZ:** o cluster tem um gravador e um leitor em AZs diferentes, o que dá resiliência ao banco sem eu gerenciar replicação manualmente.
- 📂 **Entendi o papel do EFS em servidores sem estado:** como os arquivos do WordPress ficam no sistema de arquivos compartilhado, qualquer instância nova enxerga o mesmo conteúdo e o Auto Scaling pode criá-las e removê-las livremente.
- 🔐 **Percebi o encadeamento dos grupos de segurança:** cada camada (banco, cache, EFS e aplicação) usa o próprio grupo de segurança, o que limita o acesso ao estritamente necessário.
- ⏱️ **Analisei o efeito dos parâmetros de health check:** com limite não íntegro 10 e intervalo de 60 segundos, a detecção de uma instância ruim não é imediata, e por isso o roteiro avisa que a recuperação leva alguns minutos.
- 📈 **Compreendi a política de rastreamento de destino:** definindo capacidade mínima 2 e máxima 4, o grupo ajusta o número de instâncias à carga e repõe as que forem perdidas.
- 💥 **Vi o valor da engenharia de caos:** formular uma hipótese e testá-la com o FIS dá mais confiança do que assumir que a arquitetura é resiliente. Num ambiente real, eu adicionaria uma condição de parada ao experimento, que o laboratório dispensa.
- 🔎 **Observei um detalhe do desenho:** os parâmetros do modelo de execução recebem o endpoint do banco, o EFS e o DNS do balanceador, mas não o endpoint do cache, então o roteiro provisiona o ElastiCache sem mostrar o WordPress configurado para usá-lo.
- 🧠 **Relevância para a prova:** o SAA-C03 cobra arquiteturas resilientes e de alta disponibilidade; combinar ALB, Auto Scaling em múltiplas AZs, Aurora Multi-AZ, EFS compartilhado e cache, e entender como testar a resiliência, aparece com frequência em questões de design de soluções.

---

## ☁️ Serviços Abordados

<div align="center">

![AWS CloudFormation](https://img.shields.io/badge/AWS%20CloudFormation-E7157B?style=for-the-badge&logo=awscloudformation&logoColor=white) ![Amazon VPC](https://img.shields.io/badge/Amazon%20VPC-8C4FFF?style=for-the-badge) ![Amazon Aurora](https://img.shields.io/badge/Amazon%20Aurora-3B48CC?style=for-the-badge&logo=amazonrds&logoColor=white) ![Amazon ElastiCache](https://img.shields.io/badge/Amazon%20ElastiCache-3B48CC?style=for-the-badge) ![Amazon EFS](https://img.shields.io/badge/Amazon%20EFS-569A31?style=for-the-badge) ![Elastic Load Balancing](https://img.shields.io/badge/Elastic%20Load%20Balancing-8C4FFF?style=for-the-badge) ![Amazon EC2](https://img.shields.io/badge/Amazon%20EC2-FF9900?style=for-the-badge&logo=amazonec2&logoColor=white) ![EC2 Auto Scaling](https://img.shields.io/badge/EC2%20Auto%20Scaling-FF9900?style=for-the-badge&logo=amazonec2&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-E7157B?style=for-the-badge&logo=amazoncloudwatch&logoColor=white) ![AWS FIS](https://img.shields.io/badge/AWS%20FIS-E7157B?style=for-the-badge) ![IAM](https://img.shields.io/badge/IAM-DD344C?style=for-the-badge)

</div>

| Serviço | Papel no Laboratório |
|---|---|
| 🧱 **AWS CloudFormation** | Provisiona a rede (`VPCStack`) e o modelo de execução do WordPress (`WPLaunchConfigStack`) |
| 🌐 **Amazon VPC** | `LabVPC` com sub-redes públicas e de aplicação em duas AZs |
| 🗄️ **Amazon Aurora (RDS)** | Banco de dados MySQL do WordPress, com gravador e réplica em AZs diferentes |
| ⚡ **Amazon ElastiCache** | Cluster Memcached de 2 nós como camada de cache |
| 📂 **Amazon EFS** | Armazenamento compartilhado entre as instâncias, com destinos de montagem em duas AZs |
| ⚖️ **Elastic Load Balancing** | Application Load Balancer e grupo de destino com health check |
| 🖥️ **Amazon EC2** | Servidores WordPress criados a partir do modelo de execução |
| 📈 **EC2 Auto Scaling** | Grupo `WP-ASG`, entre 2 e 4 instâncias, com política de rastreamento de destino |
| 📊 **Amazon CloudWatch** | Métricas do grupo de Auto Scaling e das instâncias |
| 💥 **AWS Fault Injection Simulator** | Experimento que termina as instâncias de uma AZ para testar a resiliência |
| 🔑 **AWS IAM** | `FISRole`, perfil usado pelo FIS para executar o experimento |

---

## 👤 Autor

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Laboratório opcional realizado na plataforma AWS Skill Builder 🚀</p>