<div align="center">

<h1>🧠 Lab 08 - Memory Game in the Cloud</h1>

**Hands-on lab: publishing a web game with a serverless architecture (S3, API Gateway, Lambda and DynamoDB)**

![Amazon S3](https://img.shields.io/badge/Amazon%20S3-Storage-569A31?style=flat-square&logo=amazons3&logoColor=white) ![API Gateway](https://img.shields.io/badge/API%20Gateway-Integration-E7157B?style=flat-square&logo=amazonapigateway&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-Compute-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon%20DynamoDB-Database-3B48CC?style=flat-square&logo=amazondynamodb&logoColor=white) ![Theme](https://img.shields.io/badge/Theme-Serverless-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Completed-2E7D32?style=flat-square)

![Goal](https://img.shields.io/badge/Goal-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Source](https://img.shields.io/badge/Source-Escola%20da%20Nuvem%20%E2%80%93%20Turma%20C10%20OUT%20%E2%80%93%20DPCN%2019-0A66C2?style=flat-square) ![Language](https://img.shields.io/badge/Language-English-2E7D32?style=flat-square)

</div>

---

## 📑 Table of Contents

- [📖 About the Project](#-about-the-project)
- [🎯 Objectives](#-objectives)
- [🧩 Scenario](#-scenario)
- [🏗️ Architecture](#%EF%B8%8F-architecture)
- [✅ Prerequisites](#-prerequisites)
- [📊 Results](#-results)
- [🔍 Validation](#-validation)
- [💡 Key Takeaways](#-key-takeaways)
- [☁️ AWS Services Covered](#%EF%B8%8F-aws-services-covered)
- [👤 Author](#-author)

---

## 📖 About the Project

In this lab, I received a Memory Game that only worked on my computer, keeping its ranking and history in simulated browser data. The mission was to put it into production on AWS with a serverless architecture: the site hosted on Amazon S3, a REST API on Amazon API Gateway, the logic in an AWS Lambda function and the match results stored in Amazon DynamoDB.

I built the solution from the back end to the front end: first the bucket with the static site, then the table, the IAM role and the Lambda function, next the API with its three endpoints and CORS and, finally, I pointed the game at the real API by editing `config.js`. At the end, I played a match and confirmed the result reached the table.

> 💬 *I learned firsthand that a complete application can run without any server to administer, and that each layer only works if the permission and configuration of the neighboring layer are right.*

---

## 🎯 Objectives

1. 🪣 Host the game files in an S3 bucket with static website hosting and a public read policy.
2. 🗃️ Create a DynamoDB table with partition key `playerId` and sort key `gameId`.
3. 🔑 Create an IAM role for Lambda with logging permission and access restricted to the table.
4. λ Create a Python Lambda function that saves results, returns the ranking and queries a player's history.
5. 🌐 Expose the function through a REST API in API Gateway (`POST /resultado`, `GET /ranking` and `GET /jogador/{nome}`) and enable CORS.
6. 🔌 Connect the game to the API through `config.js` and validate the full flow by playing a match.

---

## 🧩 Scenario

I needed to make the game available in the cloud so any player could reach it from a browser, and to store match results durably, without managing servers.

| Parameter | Value |
|---|---|
| AWS Region | US West (N. California) – `us-west-1` |
| S3 bucket (site) | `memory-game-lab-lucasbarretto` |
| Published files | `index.html`, `css/`, `js/` and `assets/` |
| DynamoDB table | `MemoryGameResults-lucasbarretto` |
| Table keys | Partition `playerId` (String) and sort `gameId` (String) |
| IAM role | `RoleMemoryGame-lucasbarretto` (`AWSLambdaBasicExecutionRole` + inline policy for DynamoDB) |
| Lambda function | `LambdaMemoryGame-lucasbarretto`, Python 3.12, 128 MB |
| REST API | `ApiMemoryGame-lucasbarretto`, Regional endpoint |
| Integration | Lambda Function with proxy integration |
| API stage | `prod` |
| CORS | `Access-Control-Allow-Origin: *` on the three resources |
| AWS account ID | `XXXX-XXXX-XXXX` (masked) |

**API endpoints**

| Method | Path | Purpose |
|---|---|---|
| `POST` | `/resultado` | Save the result of a match |
| `GET` | `/ranking` | Get the ranking of the best results |
| `GET` | `/jogador/{nome}` | Get the matches of a player |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    U["👤 Players<br/>(browser)"] -- "1. load the site" --> S3["🪣 Amazon S3<br/>Static website<br/>memory-game-lab-lucasbarretto"]
    U -- "2. JavaScript calls the API" --> APIGW["🌐 API Gateway REST (Regional)<br/>ApiMemoryGame-lucasbarretto<br/>stage prod"]
    APIGW -- "proxy integration" --> L["λ AWS Lambda<br/>LambdaMemoryGame-lucasbarretto<br/>Python 3.12"]
    L -- "PutItem · Query · Scan" --> DDB["🗃️ Amazon DynamoDB<br/>MemoryGameResults-lucasbarretto"]
    ROLE["🔑 IAM Role<br/>RoleMemoryGame-lucasbarretto"] -.-> L
    L -.-> CWL["📈 CloudWatch Logs"]
```

I drew the flow in four layers, each with one responsibility. S3 only delivers the game's static files to the browser. When the player finishes a match or opens the ranking, the game's JavaScript calls the REST API, whose address I set in `config.js`. API Gateway forwards the whole request to the Lambda function, which decides what to do based on the method and path and talks to DynamoDB. The IAM role, shown by the dotted line, gives the function only the permissions it needs: writing logs and using my table.

---

## ✅ Prerequisites

- AWS account provided by Escola da Nuvem, with first access already configured.
- Permissions for S3, DynamoDB, IAM, Lambda and API Gateway.
- Game files (`memory-game`) downloaded and unzipped: `index.html`, `css/style.css`, `js/game.js`, `js/config.js` and `assets/` (optional).
- A browser and a text editor to edit `config.js`.
- All resources created in the same Region.

> ⚠️ **Note:** Training environment with restricted IAM permissions.

---

## 📊 Results

### 1. Static website on Amazon S3

At this stage, I created the bucket `memory-game-lab-lucasbarretto`, turned off the public access block (needed for the browser to reach the site directly) and uploaded the game files. I then enabled static website hosting with `index.html` as the index document and added a bucket policy that allows public read of the objects.

The policy was generated with the AWS Policy Generator (*S3 Bucket Policy* type, `Allow` effect, principal `*`, action `GetObject`). The key detail was appending `/*` to the end of the bucket ARN, so it applies to every file inside. The policy I applied is in the repository file [`policy.json`](docs/code/policy.json): `Allow` effect, principal `*`, action `s3:GetObject` and resource `arn:aws:s3:::memory-game-lab-lucasbarretto/*`.

The screenshot shows the bucket with the `assets/`, `css/` and `js/` folders and the `index.html` file at the root, which is exactly what static hosting requires.

<div align="center"><img src="docs/images/S3.png" alt="Bucket memory-game-lab-lucasbarretto with index.html and the assets, css and js folders" width="900" /></div>

*Figure 1: Bucket `memory-game-lab-lucasbarretto` with 4 objects: `assets/`, `css/`, `index.html` (3.1 KB) and `js/`.*

### 2. REST API on Amazon API Gateway

I created the regional REST API `ApiMemoryGame-lucasbarretto` and built the game's resource structure. On every method I used the *Lambda Function* integration type with **proxy** enabled, so API Gateway passes the method, path and body of the request straight to the function `LambdaMemoryGame-lucasbarretto` (detailed in the next section), which is responsible for the HTTP response. I enabled CORS on the three resources (`/resultado`, `/ranking` and `/{nome}`), with origin `*` to make testing easier, and deployed to the `prod` stage.

| Resource | Methods |
|---|---|
| `/resultado` | `POST` (Lambda) and `OPTIONS` (CORS) |
| `/ranking` | `GET` (Lambda) and `OPTIONS` (CORS) |
| `/jogador/{nome}` | `GET` (Lambda) and `OPTIONS` (CORS) |

The screenshot shows the resource tree with `/jogador/{nome}`, `/ranking` and `/resultado`. With the `/resultado` resource selected, the methods table lists `OPTIONS` with a *Simulation* integration type (created by CORS) and `POST` integrated with Lambda, both with no authorization and no API key required.

<div align="center"><img src="docs/images/apigateway.png" alt="Resources of the ApiMemoryGame-lucasbarretto API in API Gateway with the methods of /resultado" width="900" /></div>

*Figure 2: API `ApiMemoryGame-lucasbarretto` with the `/jogador/{nome}`, `/ranking` and `/resultado` resources and the methods of the `/resultado` resource.*

### 3. IAM role and Lambda function

For Lambda, I created the role `RoleMemoryGame-lucasbarretto` with the managed policy `AWSLambdaBasicExecutionRole`, which allows sending logs to CloudWatch. I then added an inline policy granting only three actions on my table, following the principle of least privilege:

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

I then created the function `LambdaMemoryGame-lucasbarretto` (Python 3.12, from scratch, using the role above). The function's full code is in the repository file [`py_memory_game.py`](docs/code/py_memory_game.py). It receives the API Gateway event, picks the route by method and path and runs the matching DynamoDB operation:

| Function | What it does |
|---|---|
| `lambda_handler` | Routes the request by method and path (`POST /resultado`, `GET /ranking`, `GET /jogador/{nome}` and `OPTIONS` for the CORS preflight) and answers 404 or 500 for an unknown route or an internal error |
| `salvar_resultado` | Validates the request body, generates the `playerId` and `gameId` and writes the match with `PutItem` |
| `buscar_ranking` | Runs a `Scan` limited to 100 items and returns the 10 highest `score` values |
| `buscar_jogador` | Decodes the name received in the path and uses `Query` on the partition key to return the 10 most recent matches |
| `gerar_player_id` | Generates the `playerId` from the lowercase name, using MD5 |

The table name is fixed in the code (`MemoryGameResults-lucasbarretto`) and the CORS headers are returned on every response.

Optionally, the lab suggests taking the table name out of the code and using an environment variable. I would do it this way: import the `os` module, swap the table line and create, under Configuration > Environment variables, the key `TABELA_NOME` with the exact table name, with no spaces before or after.

```python
import os

TABELA_NOME = os.environ["TABELA_NOME"]   # value set in the Lambda environment variables
```

To test the function without relying on the API, I created the `teste-salvar` event on the Test tab with the content of the file [`test_lambda.json`](docs/code/test_lambda.json), which simulates a `POST /resultado` request with the body as a JSON string (player `Teste`, 800 points, 12 attempts, 60 seconds and 6 pairs).

The screenshot shows the successful run: a response with `statusCode` 200, the CORS headers and the message "Resultado salvo com sucesso", with the generated `gameId` and `playerId`. The function used 90 MB of the 128 MB configured, with a duration of about 291 ms and a cold start (*init duration*) of about 484 ms.

<div align="center"><img src="docs/images/lambda.png" alt="Test of the LambdaMemoryGame-lucasbarretto function run successfully, returning statusCode 200" width="900" /></div>

*Figure 3: Function `LambdaMemoryGame-lucasbarretto` with the `teste-salvar` test event run successfully and a 200 response.*

### 4. Amazon DynamoDB table and end-to-end test

I created the table `MemoryGameResults-lucasbarretto` with `playerId` (String) as the partition key and `gameId` (String) as the sort key. The table has to exist before the Lambda function, because its name is used in the code and in the role policy. The other attributes are added automatically when the application sends the result, with no prior registration.

With the API deployed, I copied the invoke URL of the `prod` stage and opened the project's `js/config.js` file to make two changes: replace the value of `API_URL` with the copied URL and set `MODO_LOCAL` to `false`, which makes the game stop using the browser's simulated data.

```javascript
// js/config.js (changed excerpts)
API_URL: "https://<api-id>.execute-api.us-west-1.amazonaws.com/prod",
MODO_LOCAL: false
```

I then uploaded the updated `config.js` to the bucket's `js/` folder, confirming the replacement of the existing file. I opened the site through the static hosting endpoint, played a match to the end and checked the result in the table. The DynamoDB screenshot shows the scan with 2 items: the first is the Lambda test result (`Teste`, 800 points, 12 attempts, 60 seconds, 6 pairs) and the second is a match sent by the game, from `lucas barretto` (748 points, 17 attempts, 41 seconds, 6 pairs).

<div align="center"><img src="docs/images/dynamodb.png" alt="Items of the MemoryGameResults-lucasbarretto table in DynamoDB" width="900" /></div>

*Figure 4: Table `MemoryGameResults-lucasbarretto` with 2 items: the Lambda test result and a match sent by the game.*

### 5. Database structure

The table structure has eight attributes. Only `playerId` and `gameId` make up the primary key; the other six are written by Lambda on every match. This key combination lets a single player have several matches recorded, since each match gets a unique `gameId`, and lets me query a player's history with `Query` on the partition key.

<div align="center"><img src="docs/images/db_structure.png" alt="Structure of the MemoryGameResults table with the attributes playerId, gameId, playerName, score, attempts, time, pairs and createdAt" width="600" /></div>

*Figure 5: Structure of the results table: `playerId` and `gameId` (String), `playerName` (String), `score`, `attempts`, `time` and `pairs` (Number) and `createdAt` (String).*

---

## 🔍 Validation

| Status | Item Tested | Observed Result |
|---|---|---|
| ✅ | Site published on S3 | Bucket with `index.html` at the root and the `css/`, `js/` and `assets/` folders |
| ✅ | API structure | `/resultado`, `/ranking` and `/jogador/{nome}` resources created |
| ✅ | `POST /resultado` integration | `POST` method with Lambda integration, no authorization and no API key |
| ✅ | CORS | `OPTIONS` method with simulation integration on the resources |
| ✅ | Lambda function | `teste-salvar` test with successful execution, `statusCode` 200 and message "Resultado salvo com sucesso" |
| ✅ | Write to DynamoDB | `Teste` item (800 points) in the table, with the same `gameId` and `playerId` returned by Lambda |
| ✅ | Database structure | `playerId` and `gameId` (keys) plus `playerName`, `score`, `attempts`, `time`, `pairs` and `createdAt`, as in the structure table and the DynamoDB columns |
| ✅ | Role permission | The function was able to write to the table with the restricted inline access policy |
| ✅ | Real match sent by the game | `lucas barretto` item (748 points) in the table, consistent with a result sent by the page |
| ⚠️ | Deploy to the `prod` stage and `config.js` | No dedicated screenshot; confirmed indirectly by the real match item in DynamoDB |
| ⚠️ | `GET /ranking` and `GET /jogador/{nome}` routes | No screenshot of calls to these routes in this documentation |

---

## 💡 Key Takeaways

- 🧱 **I learned the end-to-end serverless architecture in practice:** S3 serves the front end, API Gateway exposes the API, Lambda runs the logic and DynamoDB stores the data, with no servers to manage.
- 🔌 **I understood proxy integration:** with it, API Gateway hands the full event to Lambda, which is responsible for routing by method and path and building the HTTP response.
- 🌍 **I grasped why CORS is needed:** the site and the API live on different origins, so the browser sends an `OPTIONS` preflight request before the `POST`, and the response must carry the `Access-Control-*` headers.
- 🔑 **I noticed the principle of least privilege in practice:** Lambda received only `PutItem`, `Query` and `Scan` on my table, besides the logging basics.
- 🗝️ **I analyzed the composite key design:** `playerId` as partition and `gameId` as sort allow several matches per player and an efficient history lookup with `Query`.
- 🚀 **I understood that API changes only take effect after a deploy:** any change in API Gateway must be deployed to a stage, such as `prod`, to reach the game.
- 🛡️ **I observed security points to improve for production:** a publicly readable bucket, CORS with origin `*`, an API with no authorization, a player ID derived from the name with MD5 and a ranking built with `Scan`, which does not scale well.
- 🧠 **Relevance for the exam:** SAA-C03 tests decoupled, scalable serverless architectures; knowing how to combine S3 (static website), API Gateway, Lambda and DynamoDB, and how IAM roles, CORS and deployment stages fit together, comes up often in solution design questions.

---

## ☁️ AWS Services Covered

<div align="center">

![Amazon S3](https://img.shields.io/badge/Amazon%20S3-569A31?style=for-the-badge&logo=amazons3&logoColor=white) ![API Gateway](https://img.shields.io/badge/API%20Gateway-E7157B?style=for-the-badge&logo=amazonapigateway&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-FF9900?style=for-the-badge&logo=awslambda&logoColor=white) ![Amazon DynamoDB](https://img.shields.io/badge/Amazon%20DynamoDB-3B48CC?style=for-the-badge&logo=amazondynamodb&logoColor=white) ![IAM](https://img.shields.io/badge/IAM-DD344C?style=for-the-badge) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-E7157B?style=for-the-badge&logo=amazoncloudwatch&logoColor=white)

</div>

| Service | Role in the Lab |
|---|---|
| 🪣 **Amazon S3** | Hosts the game's static files as a public website |
| 🌐 **Amazon API Gateway** | Exposes the REST API (`/resultado`, `/ranking` and `/jogador/{nome}`) and applies CORS |
| λ **AWS Lambda** | Runs the game logic: saves results, builds the ranking and queries the history |
| 🗃️ **Amazon DynamoDB** | Stores the match results, with `playerId` and `gameId` as keys |
| 🔑 **AWS IAM** | Lambda role with logging and access restricted to the table |
| 📈 **Amazon CloudWatch** | Receives the Lambda function's execution logs |

---

## 👤 Author

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Lab completed as part of the Escola da Nuvem program, Turma C10 OUT – DPCN 19 🚀</p>