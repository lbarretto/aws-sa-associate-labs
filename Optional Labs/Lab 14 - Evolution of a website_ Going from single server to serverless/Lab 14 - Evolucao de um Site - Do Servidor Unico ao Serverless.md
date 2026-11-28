<div align="center">

<h1>🍦 Evolução de um Site: do Servidor Único ao Serverless</h1>

**Laboratório prático: do site estático no S3 ao site dinâmico no EC2 com banco de dados serverless no DynamoDB**

![S3](https://img.shields.io/badge/Amazon-S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon-EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![DynamoDB](https://img.shields.io/badge/Amazon-DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white) ![Tema](https://img.shields.io/badge/Tema-Arquitetura%20Serverless-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2E7D32?style=flat-square)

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

Neste laboratório, acompanhei o crescimento de uma sorveteria fictícia e fui evoluindo a arquitetura do site dela conforme o negócio exigia mais. Comecei publicando uma página estática com os sabores em um bucket do Amazon S3. Em seguida, validei a versão dinâmica, hospedada em uma instância EC2 com pilha LAMP e inventário em banco de dados. Por fim, enfrentei o cenário em que um vídeo viral estourou o tráfego e o banco MySQL local deixou de dar conta, e então migrei os dados para o Amazon DynamoDB.

Foi uma forma muito clara de enxergar, na prática, por que cada etapa da evolução existe e que problema ela resolve.

> 💬 *Cada salto de arquitetura (estático, dinâmico, serverless) responde a uma necessidade real do negócio, e escolher o serviço gerenciado certo remove o gargalo de escala antes que ele vire indisponibilidade.*

---

## 🎯 Objetivos

1. 📦 Fazer upload dos arquivos de um site estático para um bucket do Amazon S3 já preparado para hospedagem.
2. 🌐 Testar o site estático acessando o objeto `index.html` pelo navegador.
3. 🖥️ Verificar o site dinâmico em execução em uma instância EC2 com pilha LAMP.
4. 🗄️ Cadastrar um novo sabor de sorvete na tabela `Products` do Amazon DynamoDB pelo console.
5. 🔌 Conectar à instância EC2 pelo Session Manager e executar o script que troca o banco MySQL pelo DynamoDB.
6. ✔️ Validar que o site passou a exibir os dados vindos do DynamoDB.

---

## 🧩 Cenário

A UmaEmpresa de Sorvete precisava de presença na web e foi crescendo em três fases. Na primeira, bastava um site estático. Na segunda, os clientes passaram a querer ver o sabor do dia e saber quando algo esgotava, o que exigiu conteúdo dinâmico com banco de dados. Na terceira, o aumento súbito de acessos sobrecarregou o MySQL local e gerou erros para os clientes, o que justificou a migração para um banco que escala sozinho. O ambiente já veio com boa parte da infraestrutura pronta, e minha atuação se concentrou em publicar, verificar e migrar.

| Parâmetro | Valor |
|---|---|
| Região AWS | Não informada no roteiro (mantive a região padrão do laboratório) |
| Bucket S3 | Bucket com `s3htmlbucket` no nome |
| Hospedagem de site no S3 | Ativada, com documento de índice `index.html` |
| Permissão do bucket | Política de bucket liberando `s3:GetObject` |
| Conteúdo do site estático | `index.html`, `style.css` e pasta `images` (do arquivo `static-site.zip`) |
| Instância EC2 | Instância com o nome `Ice Cream` |
| Pilha do site dinâmico | Linux, Apache, MariaDB (MySQL) e PHP (LAMP) |
| Acesso ao site dinâmico | HTTP (não HTTPS) pelo IPv4 público da instância |
| Tabela DynamoDB | `Products`, com `id` como partition key |
| Atributos do novo item | `id` = 1, `ProductFlavor` = Cinnamon-spiced Chocolate, `ProductPrice` = 7.99 |
| Acesso à instância | Session Manager, pelo botão Conectar do console EC2 |
| Permissões | Política e perfis do IAM já ajustados para o acesso ao DynamoDB |

---

## 🏗️ Arquitetura

```mermaid
flowchart LR
    subgraph F1["🍦 Fase 1: Site estático"]
        C1["👤 Cliente"] --> S3["🪣 Amazon S3<br/>s3htmlbucket<br/>index.html + css + images"]
    end

    subgraph F2["🖥️ Fase 2: Site dinâmico"]
        C2["👤 Cliente"] --> EC2A["🖥️ Amazon EC2 'Ice Cream'<br/>Linux + Apache + PHP"]
        EC2A --> DB["🗄️ MariaDB / MySQL<br/>local na instância"]
    end

    subgraph F3["⚡ Fase 3: Banco serverless"]
        C3["👤 Cliente"] --> EC2B["🖥️ Amazon EC2 'Ice Cream'<br/>Linux + Apache + PHP"]
        EC2B --> DDB["⚡ Amazon DynamoDB<br/>tabela Products"]
        IAM["🔑 IAM<br/>permissões de acesso"] -.-> EC2B
    end

    F1 --> F2 --> F3
```

Montei o diagrama como uma linha do tempo em três fases para deixar a evolução visível. Na primeira, o cliente recebe arquivos estáticos direto do S3, sem nenhum servidor para administrar. Na segunda, o tráfego passa a chegar a uma instância EC2 em que o Apache executa o PHP, que por sua vez consulta o MySQL (MariaDB) instalado na própria máquina. Na terceira, mantive a mesma camada web, mas substituí o banco local pelo DynamoDB, que escala conforme a demanda. O acesso do EC2 ao DynamoDB depende das permissões do IAM, e por isso o desenhei como uma dependência da instância. Percebi que a migração foi parcial, já que o banco ficou serverless, mas a camada web continuou rodando em EC2.

---

## ✅ Pré-requisitos

- 🧠 Navegação básica pelo Console de Gerenciamento da AWS.
- 🪣 Noções de Amazon S3, incluindo hospedagem de sites estáticos e políticas de bucket.
- 🖥️ Familiaridade básica com Amazon EC2 e com o conceito de pilha LAMP.
- 🗄️ Noções de bancos relacionais (MySQL) e NoSQL (DynamoDB).
- 💻 Um computador local para baixar e descompactar o arquivo `static-site.zip`.
- 🔓 Navegador sem bloqueadores de pop-up ou script que impeçam o início do laboratório.

---

## 📊 Resultado

Como este laboratório não utiliza capturas de tela, registrei abaixo cada teste e ação que realizei, com o que observei em cada etapa.

| Teste / Ação Realizada | Resultado Observado | Status |
|---|---|---|
| Baixei o `static-site.zip` e descompactei em uma pasta local | Obtive o `index.html`, o `style.css` e a pasta `images` | ✅ |
| Fiz upload de todos os arquivos e pastas para o bucket `s3htmlbucket` | O console exibiu a mensagem de upload bem-sucedido | ✅ |
| Conferi o conteúdo do bucket | O `index.html` e o `style.css` estavam na raiz e a pasta `images` continha a imagem do sorvete | ✅ |
| Abri a URL do objeto `index.html` em uma nova guia | O site estático da sorveteria carregou normalmente | ✅ |
| Localizei a instância `Ice Cream` no EC2 e copiei o IPv4 público | Consegui o endereço necessário para o teste do site dinâmico | ✅ |
| Acessei o IPv4 público pelo navegador usando HTTP | O site dinâmico carregou listando sabores e preços vindos do banco de dados | ✅ |
| Criei o item na tabela `Products` do DynamoDB | O item foi salvo com `id`, `ProductFlavor` e `ProductPrice` | ✅ |
| Conectei à instância `Ice Cream` pelo Session Manager | Obtive uma sessão de terminal direto pelo navegador | ✅ |
| Executei o script de migração fornecido pelo laboratório | A saída indicou a troca do `index.php` pela versão serverless e o reinício do Apache | ✅ |
| Atualizei a página do site dinâmico | O site passou a exibir o sabor Cinnamon-spiced Chocolate com o preço 7.99, vindo do DynamoDB | ✅ |

---

## 🔍 Validação

| Status | Item Testado | Resultado Observado |
|---|---|---|
| ✅ | Upload dos arquivos estáticos no S3 | Upload concluído com `index.html`, `style.css` e `images` |
| ✅ | Site estático via URL do objeto | Página da sorveteria exibida corretamente |
| ✅ | Site dinâmico na instância EC2 | Sabores e preços retornados pelo banco MySQL |
| ✅ | Novo item na tabela `Products` | Sabor e preço cadastrados no DynamoDB pelo console |
| ✅ | Migração do banco de dados | Script executado e Apache reiniciado com sucesso |
| ✅ | Site consumindo o DynamoDB | Novo sabor e novo preço exibidos após atualizar a página |

---

## 💡 Principais Aprendizados

- 🪣 **Aprendi na prática que** o S3 resolve muito bem a hospedagem de conteúdo estático, mas depende de duas coisas: a hospedagem de sites ativada, com um documento de índice, e uma política de bucket que permita a leitura dos objetos.
- 🖥️ **Compreendi a importância de** separar conteúdo estático de dinâmico: quando o site precisa refletir estoque e preços em tempo real, entra a necessidade de uma camada de aplicação e de um banco de dados.
- 📈 **Analisei os impactos de** manter o banco de dados na própria instância: ele vira o gargalo de escala e a causa dos erros quando o tráfego explode.
- ⚡ **Entendi que** o DynamoDB, por ser serverless, ajusta a capacidade à demanda sem que eu precise provisionar ou administrar servidores de banco.
- 🔑 **Percebi que** o acesso do EC2 ao DynamoDB depende de permissões do IAM, e que o lab já as entregava ajustadas, o que reforça a lógica de dar apenas o acesso necessário.
- 🔌 **Vi o valor do** Session Manager para acessar a instância pelo console, sem precisar abrir porta de entrada para acesso remoto.
- 🧠 **Relevância para a prova:** o SAA-C03 cobra a escolha entre S3 para sites estáticos, EC2 para aplicações dinâmicas e DynamoDB para bancos com escala automática, além de desacoplar o banco da camada de aplicação, usar serviços gerenciados para reduzir a carga operacional e conceder permissões via IAM com menor privilégio.

---

## ☁️ Serviços Abordados

![S3](https://img.shields.io/badge/Amazon%20S3-569A31?style=flat-square&logo=amazons3&logoColor=white) ![EC2](https://img.shields.io/badge/Amazon%20EC2-FF9900?style=flat-square&logo=amazonec2&logoColor=white) ![DynamoDB](https://img.shields.io/badge/Amazon%20DynamoDB-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white) ![IAM](https://img.shields.io/badge/AWS%20IAM-DD344C?style=flat-square&logo=amazonaws&logoColor=white) ![Systems Manager](https://img.shields.io/badge/Systems%20Manager-232F3E?style=flat-square&logo=amazonaws&logoColor=white)

| Serviço | Papel no Laboratório |
|---|---|
| Amazon S3 | Hospedou o site estático da sorveteria (HTML, CSS e imagens) |
| Amazon EC2 | Executou o site dinâmico com pilha LAMP (Linux, Apache, MariaDB e PHP) |
| Amazon DynamoDB | Substituiu o MySQL local como banco de dados serverless da tabela `Products` |
| AWS IAM | Forneceu as permissões para a instância acessar o DynamoDB |
| AWS Systems Manager (Session Manager) | Permitiu conectar ao terminal da instância pelo console para rodar o script de migração |

---

## 👤 Autor

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Laboratório opcional realizado na plataforma AWS Skill Builder 🚀</p>
