<div align="center">

<h1>🧠 Lab 08 - Jogo da Memória na Nuvem</h1>

**Laboratório prático: publicando um jogo web com arquitetura serverless (S3, API Gateway, Lambda e DynamoDB)**

![Amazon S3](https://img.shields.io/badge/Amazon%20S3-Storage-569A31?style=flat-square&logo=amazons3&logoColor=white) ![API Gateway](https://img.shields.io/badge/API%20Gateway-Integration-E7157B?style=flat-square&logo=amazonapigateway&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-Compute-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon%20DynamoDB-Database-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white) ![Tema](https://img.shields.io/badge/Tema-Serverless-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2E7D32?style=flat-square)

![Objetivo](https://img.shields.io/badge/Objetivo-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Origem](https://img.shields.io/badge/Origem-Escola%20da%20Nuvem%20%E2%80%93%20Turma%20C10%20OUT%20%E2%80%93%20DPCN%2019-0A66C2?style=flat-square) ![Idioma](https://img.shields.io/badge/Idioma-Portugu%C3%AAs%20(PT--BR)-2E7D32?style=flat-square)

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

Neste laboratório, eu recebi um Jogo da Memória que funcionava apenas no meu computador, guardando ranking e histórico em dados simulados no navegador. A missão era colocá-lo em produção na AWS com uma arquitetura serverless: o site hospedado no Amazon S3, uma API REST no Amazon API Gateway, a lógica em uma função AWS Lambda e os resultados das partidas gravados no Amazon DynamoDB.

Eu construí a solução de trás para frente: primeiro o bucket com o site estático, depois a tabela, a role do IAM e a função Lambda, em seguida a API com seus três endpoints e o CORS e, por fim, apontei o jogo para a API real alterando o `config.js`. No final, joguei uma partida e confirmei que o resultado chegou à tabela.

> 💬 *Aprendi na prática que uma aplicação completa pode rodar sem nenhum servidor para administrar, e que cada camada só funciona se a permissão e a configuração da camada vizinha estiverem corretas.*

---

## 🎯 Objetivos

1. 🪣 Hospedar os arquivos do jogo em um bucket S3 com hospedagem de site estático e política de leitura pública.
2. 🗃️ Criar uma tabela no DynamoDB com chave de partição `playerId` e chave de classificação `gameId`.
3. 🔑 Criar uma role do IAM para a Lambda com permissão de logs e acesso restrito à tabela.
4. λ Criar uma função Lambda em Python que salva resultados, devolve o ranking e consulta o histórico de um jogador.
5. 🌐 Expor a função com uma API REST no API Gateway (`POST /resultado`, `GET /ranking` e `GET /jogador/{nome}`) e habilitar o CORS.
6. 🔌 Conectar o jogo à API pelo `config.js` e validar o fluxo completo jogando uma partida.

---

## 🧩 Cenário

Eu precisava disponibilizar o jogo na nuvem para qualquer jogador acessar pelo navegador e armazenar os resultados das partidas de forma durável, sem gerenciar servidores.

| Parâmetro | Valor |
|---|---|
| Região AWS | US West (N. California) – `us-west-1` |
| Bucket S3 (site) | `memory-game-lab-lucasbarretto` |
| Arquivos publicados | `index.html`, `css/`, `js/` e `assets/` |
| Tabela DynamoDB | `MemoryGameResults-lucasbarretto` |
| Chaves da tabela | Partição `playerId` (String) e classificação `gameId` (String) |
| Role do IAM | `RoleMemoryGame-lucasbarretto` (`AWSLambdaBasicExecutionRole` + política em linha para DynamoDB) |
| Função Lambda | `LambdaMemoryGame-lucasbarretto`, Python 3.12, 128 MB |
| API REST | `ApiMemoryGame-lucasbarretto`, endpoint Regional |
| Integração | Lambda Function com integração de proxy |
| Estágio da API | `prod` |
| CORS | `Access-Control-Allow-Origin: *` nos três recursos |
| ID da conta AWS | `XXXX-XXXX-XXXX` (mascarado) |

**Endpoints da API**

| Método | Caminho | Função |
|---|---|---|
| `POST` | `/resultado` | Salvar o resultado de uma partida |
| `GET` | `/ranking` | Consultar o ranking dos melhores resultados |
| `GET` | `/jogador/{nome}` | Consultar as partidas de um jogador |

---

## 🏗️ Arquitetura

```mermaid
flowchart LR
    U["👤 Jogadores<br/>(navegador)"] -- "1. carregam o site" --> S3["🪣 Amazon S3<br/>Site estático<br/>memory-game-lab-lucasbarretto"]
    U -- "2. JavaScript chama a API" --> APIGW["🌐 API Gateway REST (Regional)<br/>ApiMemoryGame-lucasbarretto<br/>estágio prod"]
    APIGW -- "integração de proxy" --> L["λ AWS Lambda<br/>LambdaMemoryGame-lucasbarretto<br/>Python 3.12"]
    L -- "PutItem · Query · Scan" --> DDB["🗃️ Amazon DynamoDB<br/>MemoryGameResults-lucasbarretto"]
    ROLE["🔑 IAM Role<br/>RoleMemoryGame-lucasbarretto"] -.-> L
    L -.-> CWL["📈 CloudWatch Logs"]
```

Eu desenhei o fluxo em quatro camadas, cada uma com uma responsabilidade. O S3 só entrega os arquivos estáticos do jogo ao navegador. Quando o jogador termina uma partida ou abre o ranking, o JavaScript do jogo chama a API REST, cujo endereço configurei no `config.js`. O API Gateway encaminha a requisição inteira para a função Lambda, que decide o que fazer conforme o método e o caminho e conversa com o DynamoDB. A role do IAM, representada pela linha pontilhada, dá à função apenas as permissões de que ela precisa: escrever logs e usar a minha tabela.

---

## ✅ Pré-requisitos

- Conta AWS fornecida pela Escola da Nuvem, com o primeiro acesso já configurado.
- Permissões para S3, DynamoDB, IAM, Lambda e API Gateway.
- Arquivos do jogo (`memory-game`) baixados e descompactados: `index.html`, `css/style.css`, `js/game.js`, `js/config.js` e `assets/` (opcional).
- Um navegador e um editor de texto para ajustar o `config.js`.
- Todos os recursos criados na mesma região.

> ⚠️ **Nota:** Ambiente de capacitação com permissões IAM restritas.

---

## 📊 Resultado

### 1. Site estático no Amazon S3

Nesta etapa, criei o bucket `memory-game-lab-lucasbarretto`, desativei o bloqueio de acesso público (necessário para o navegador acessar o site diretamente) e enviei os arquivos do jogo. Depois ativei a hospedagem de site estático com `index.html` como documento de índice e adicionei uma política de bucket que permite a leitura pública dos objetos.

A política foi gerada pelo Gerador de Políticas da AWS (tipo *S3 Bucket Policy*, efeito `Allow`, principal `*`, ação `GetObject`). O ponto de atenção foi acrescentar `/*` ao final do ARN do bucket, para valer para todos os arquivos dentro dele. A política que apliquei está no arquivo [`policy.json`](docs/code/policy.json) do repositório: efeito `Allow`, principal `*`, ação `s3:GetObject` e recurso `arn:aws:s3:::memory-game-lucasbarretto/*`.

O print mostra o bucket com as pastas `assets/`, `css/` e `js/` e o arquivo `index.html` na raiz, que é exatamente o que a hospedagem estática exige.

<div align="center"><img src="docs/images/S3.png" alt="Bucket memory-game-lab-lucasbarretto com index.html e as pastas assets, css e js" width="900" /></div>

*Figura 1: Bucket `memory-game-lab-lucasbarretto` com 4 objetos: `assets/`, `css/`, `index.html` (3,1 KB) e `js/`.*

### 2. API REST no Amazon API Gateway

Criei a API REST regional `ApiMemoryGame-lucasbarretto` e montei a estrutura de recursos do jogo. Em cada método usei a integração do tipo *Lambda Function* com a opção de **proxy** ativada, para o API Gateway repassar método, caminho e corpo da requisição direto à função `LambdaMemoryGame-lucasbarretto` (detalhada na próxima seção), que fica responsável pela resposta HTTP. Habilitei o CORS nos três recursos (`/resultado`, `/ranking` e `/{nome}`), com origem `*` para facilitar os testes, e fiz o deploy no estágio `prod`.

| Recurso | Métodos |
|---|---|
| `/resultado` | `POST` (Lambda) e `OPTIONS` (CORS) |
| `/ranking` | `GET` (Lambda) e `OPTIONS` (CORS) |
| `/jogador/{nome}` | `GET` (Lambda) e `OPTIONS` (CORS) |

O print mostra a árvore de recursos com `/jogador/{nome}`, `/ranking` e `/resultado`. No recurso `/resultado` selecionado, a tabela de métodos lista o `OPTIONS` com integração do tipo *Simulação* (criado pelo CORS) e o `POST` integrado à Lambda, ambos sem autorização e sem exigir chave de API.

<div align="center"><img src="docs/images/apigateway.png" alt="Recursos da API ApiMemoryGame-lucasbarretto no API Gateway com os métodos de /resultado" width="900" /></div>

*Figura 2: API `ApiMemoryGame-lucasbarretto` com os recursos `/jogador/{nome}`, `/ranking` e `/resultado` e os métodos do recurso `/resultado`.*

### 3. Role do IAM e função Lambda

Para a Lambda, criei a role `RoleMemoryGame-lucasbarretto` com a política gerenciada `AWSLambdaBasicExecutionRole`, que permite enviar logs ao CloudWatch. Em seguida adicionei uma política em linha liberando somente três ações na minha tabela, seguindo o princípio do menor privilégio:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "dynamodb:PutItem",
        "dynamodb:Query",
        "dynamodb:Scan"
      ],
      "Resource": "arn:aws:dynamodb:*:*:table/MemoryGameResults-lucasbarretto"
    }
  ]
}
```

Depois criei a função `LambdaMemoryGame-lucasbarretto` (Python 3.12, a partir do zero, usando a role acima). O código completo da função está no arquivo [`py_memory_game.py`](docs/code/py_memory_game.py) do repositório. Ela recebe o evento do API Gateway, decide a rota pelo método e pelo caminho e executa a operação correspondente no DynamoDB:

| Função | O que faz |
|---|---|
| `lambda_handler` | Roteia a requisição por método e caminho (`POST /resultado`, `GET /ranking`, `GET /jogador/{nome}` e `OPTIONS` para o preflight do CORS) e responde 404 ou 500 em rota desconhecida ou erro interno |
| `salvar_resultado` | Valida o corpo da requisição, gera o `playerId` e o `gameId` e grava a partida com `PutItem` |
| `buscar_ranking` | Faz um `Scan` limitado a 100 itens e devolve os 10 maiores `score` |
| `buscar_jogador` | Decodifica o nome recebido no caminho e usa `Query` pela chave de partição para devolver as 10 partidas mais recentes |
| `gerar_player_id` | Gera o `playerId` a partir do nome em minúsculas, usando MD5 |

O nome da tabela fica fixo no código (`MemoryGameResults-lucasbarretto`) e os cabeçalhos CORS são devolvidos em todas as respostas.

Opcionalmente, o laboratório propõe tirar o nome da tabela do código e usar uma variável de ambiente. Eu faria assim: importo o módulo `os`, troco a linha da tabela e crio, em Configuração > Variáveis de ambiente, a chave `TABELA_NOME` com o nome exato da tabela, sem espaços antes ou depois.

```python
import os

TABELA_NOME = os.environ["TABELA_NOME"]   # valor definido nas variáveis de ambiente da Lambda
```

Para testar a função sem depender da API, criei na aba Testar o evento `teste-salvar` com o conteúdo do arquivo [`test_lambda.json`](docs/code/test_lambda.json), que simula uma requisição `POST /resultado` com o corpo em formato de texto JSON (jogador `Teste`, 800 pontos, 12 tentativas, 60 segundos e 6 pares).

O print mostra a execução bem-sucedida: resposta com `statusCode` 200, os cabeçalhos CORS e a mensagem "Resultado salvo com sucesso", com o `gameId` e o `playerId` gerados. A função usou 90 MB dos 128 MB configurados, com duração de cerca de 291 ms e início a frio (*init duration*) de cerca de 484 ms.

<div align="center"><img src="docs/images/lambda.png" alt="Teste da função LambdaMemoryGame-lucasbarretto executado com sucesso, retornando statusCode 200" width="900" /></div>

*Figura 3: Função `LambdaMemoryGame-lucasbarretto` com o evento de teste `teste-salvar` executado com sucesso e resposta 200.*

### 4. Tabela no Amazon DynamoDB e teste de ponta a ponta

Criei a tabela `MemoryGameResults-lucasbarretto` com `playerId` (String) como chave de partição e `gameId` (String) como chave de classificação. A tabela precisa existir antes da função Lambda, porque o nome dela é usado no código e na política da role. Os demais atributos entram automaticamente quando a aplicação envia o resultado, sem cadastro prévio.

Com a API implantada, copiei a URL de invocação do estágio `prod` e abri o arquivo `js/config.js` do projeto para fazer duas alterações: trocar o valor de `API_URL` pela URL copiada e mudar `MODO_LOCAL` para `false`, o que faz o jogo parar de usar os dados simulados do navegador.

```javascript
// js/config.js (trechos alterados)
API_URL: "https://<id-da-api>.execute-api.us-west-1.amazonaws.com/prod",
MODO_LOCAL: false
```

Em seguida, enviei o `config.js` atualizado para a pasta `js/` do bucket, confirmando a substituição do arquivo existente. Abri o site pelo endpoint de hospedagem estática, joguei uma partida até o fim e conferi o resultado na tabela. O print do DynamoDB mostra a varredura com 2 itens: o primeiro é o resultado do teste da Lambda (`Teste`, 800 pontos, 12 tentativas, 60 segundos, 6 pares) e o segundo é uma partida enviada pelo jogo, de `lucas barretto` (748 pontos, 17 tentativas, 41 segundos, 6 pares).

<div align="center"><img src="docs/images/dynamodb.png" alt="Itens da tabela MemoryGameResults-lucasbarretto no DynamoDB" width="900" /></div>

*Figura 4: Tabela `MemoryGameResults-lucasbarretto` com 2 itens: o resultado do teste da Lambda e uma partida enviada pelo jogo.*

### 5. Estrutura do banco de dados

A estrutura da tabela tem oito atributos. Apenas `playerId` e `gameId` formam a chave primária; os outros seis são gravados pela Lambda a cada partida. Essa combinação de chaves permite que um mesmo jogador tenha várias partidas registradas, já que cada partida recebe um `gameId` único, e permite consultar o histórico de um jogador com `Query` pela chave de partição.

<div align="center"><img src="docs/images/db_structure.png" alt="Estrutura da tabela MemoryGameResults com os atributos playerId, gameId, playerName, score, attempts, time, pairs e createdAt" width="600" /></div>

*Figura 5: Estrutura da tabela de resultados: `playerId` e `gameId` (String), `playerName` (String), `score`, `attempts`, `time` e `pairs` (Number) e `createdAt` (String).*

---

## 🔍 Validação

| Status | Item Testado | Resultado Observado |
|---|---|---|
| ✅ | Site publicado no S3 | Bucket com `index.html` na raiz e as pastas `css/`, `js/` e `assets/` |
| ✅ | Função Lambda | Teste `teste-salvar` com execução bem-sucedida, `statusCode` 200 e mensagem "Resultado salvo com sucesso" |
| ✅ | Gravação no DynamoDB | Item `Teste` (800 pontos) na tabela, com o mesmo `gameId` e `playerId` devolvidos pela Lambda |
| ✅ | Estrutura do banco de dados | Atributos `playerId` e `gameId` (chaves) mais `playerName`, `score`, `attempts`, `time`, `pairs` e `createdAt`, como na tabela de estrutura e nas colunas do DynamoDB |
| ✅ | Permissão da role | A função conseguiu gravar na tabela com a política em linha de acesso restrito |
| ✅ | Estrutura da API | Recursos `/resultado`, `/ranking` e `/jogador/{nome}` criados |
| ✅ | Integração do `POST /resultado` | Método `POST` com integração Lambda, sem autorização e sem chave de API |
| ✅ | CORS | Método `OPTIONS` com integração de simulação nos recursos |
| ✅ | Partida real enviada pelo jogo | Item de `lucas barretto` (748 pontos) na tabela, compatível com um resultado enviado pela página |
| ⚠️ | Deploy no estágio `prod` e `config.js` | Sem print dedicado; confirmados indiretamente pelo item da partida real no DynamoDB |
| ⚠️ | Rotas `GET /ranking` e `GET /jogador/{nome}` | Sem print de chamada a essas rotas nesta documentação |

---

## 💡 Principais Aprendizados

- 🧱 **Aprendi na prática a arquitetura serverless de ponta a ponta:** S3 serve o front-end, o API Gateway expõe a API, a Lambda executa a lógica e o DynamoDB guarda os dados, tudo sem gerenciar servidores.
- 🔌 **Compreendi a integração de proxy:** com ela, o API Gateway entrega o evento completo à Lambda, que fica responsável por rotear pelo método e pelo caminho e por montar a resposta HTTP.
- 🌍 **Entendi por que o CORS é necessário:** o site e a API ficam em origens diferentes, então o navegador faz uma requisição `OPTIONS` de preflight antes do `POST`, e a resposta precisa trazer os cabeçalhos `Access-Control-*`.
- 🔑 **Percebi o princípio do menor privilégio na prática:** a Lambda recebeu apenas `PutItem`, `Query` e `Scan` sobre a minha tabela, além do básico de logs.
- 🗝️ **Analisei a modelagem da chave composta:** `playerId` como partição e `gameId` como classificação permitem várias partidas por jogador e uma consulta eficiente do histórico com `Query`.
- 🚀 **Compreendi que mudanças na API só valem após o deploy:** qualquer alteração no API Gateway precisa ser implantada em um estágio, como `prod`, para chegar ao jogo.
- 🛡️ **Observei pontos de segurança a evoluir para produção:** bucket com leitura pública, CORS com origem `*`, API sem autorização, ID do jogador derivado do nome com MD5 e ranking feito por `Scan`, que não escala bem.
- 🧠 **Relevância para a prova:** o SAA-C03 cobra arquiteturas serverless desacopladas e escaláveis; saber como combinar S3 (site estático), API Gateway, Lambda e DynamoDB, e como roles do IAM, CORS e estágios de implantação se encaixam, aparece com frequência em questões de design de soluções.

---

## ☁️ Serviços Abordados

<div align="center">

![Amazon S3](https://img.shields.io/badge/Amazon%20S3-569A31?style=for-the-badge&logo=amazons3&logoColor=white) ![API Gateway](https://img.shields.io/badge/API%20Gateway-E7157B?style=for-the-badge&logo=amazonapigateway&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-FF9900?style=for-the-badge&logo=awslambda&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon%20DynamoDB-3B48CC?style=for-the-badge&logo=amazondynamodb&logoColor=white) ![IAM](https://img.shields.io/badge/IAM-DD344C?style=for-the-badge) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-E7157B?style=for-the-badge&logo=amazoncloudwatch&logoColor=white)

</div>

| Serviço | Papel no Laboratório |
|---|---|
| 🪣 **Amazon S3** | Hospeda os arquivos estáticos do jogo como site público |
| 🌐 **Amazon API Gateway** | Expõe a API REST (`/resultado`, `/ranking` e `/jogador/{nome}`) e aplica o CORS |
| λ **AWS Lambda** | Executa a lógica do jogo: salva resultados, monta o ranking e consulta o histórico |
| 🗃️ **Amazon DynamoDB** | Armazena os resultados das partidas, com `playerId` e `gameId` como chaves |
| 🔑 **AWS IAM** | Role da Lambda com logs e acesso restrito à tabela |
| 📈 **Amazon CloudWatch** | Recebe os logs de execução da função Lambda |

---

## 👤 Autor

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Laboratório realizado como parte do programa Escola da Nuvem, Turma C10 OUT – DPCN 19 🚀</p>