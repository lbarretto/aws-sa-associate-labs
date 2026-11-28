<div align="center">

<h1>🔐 Implement Custom Authentication with Amazon Cognito</h1>

**Hands-on lab: sign-in flow with a custom challenge using a Cognito user pool and three AWS Lambda triggers**

![Amazon Cognito](https://img.shields.io/badge/Amazon%20Cognito-Security-DD344C?style=flat-square&logo=amazoncognito&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-Compute-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-Monitoring-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![IAM](https://img.shields.io/badge/IAM-Security-DD344C?style=flat-square) ![Theme](https://img.shields.io/badge/Theme-Custom%20Authentication-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Completed-2E7D32?style=flat-square)

![Goal](https://img.shields.io/badge/Goal-AWS%20Certified%20Solutions%20Architect%20Associate-232F3E?style=flat-square&logo=amazonaws&logoColor=white) ![Source](https://img.shields.io/badge/Source-Platform%20%E2%80%93%20AWS%20Skill%20Builder-232F3E?style=flat-square) ![Language](https://img.shields.io/badge/Language-English-2E7D32?style=flat-square)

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

In this lab, I implemented a custom authentication flow in Amazon Cognito. Instead of relying only on the default username and password sign-in, I configured the user pool to present an extra challenge: a six-digit verification code generated on every sign-in attempt. Driving this flow are three AWS Lambda functions attached to the user pool as triggers, each with a well-defined role: decide the next step, create the challenge and verify the answer.

After building the three functions, I created a test user and validated each trigger in isolation, using test events and reading the messages each function wrote to the Amazon CloudWatch logs.

> 💬 *I learned firsthand that Cognito lets me swap the sign-in logic for my own code: it orchestrates the flow, and the Lambda functions decide the challenge and whether the answer is correct.*

---

## 🎯 Objectives

1. 🔐 Configure an Amazon Cognito user pool for a custom authentication flow.
2. λ Create the three flow Lambda functions (`DefineAuthChallenge`, `CreateAuthChallenge` and `VerifyAuthChallengeResponse`) and attach them as triggers.
3. 👤 Create a test user in the user pool.
4. 🧪 Test each function with its own JSON event.
5. 📈 Validate the flow's behavior through the Amazon CloudWatch logs.

---

## 🧩 Scenario

I needed to replace the default sign-in with a custom challenge, without depending on an external authentication service. The Cognito flow for this uses three Lambda triggers that work in sequence: the first decides what the next step is, the second creates the challenge with its expected answer and the third compares the user's answer with the expected one.

| Parameter | Value |
|---|---|
| Platform | AWS Skill Builder (SPL-TF-100-SICOGN-1) |
| AWS Region | The one set by the lab environment (not changed) |
| Application type | Single-page application (SPA), named `CustomAuthApp` |
| User pool | `custom_app` (renamed after creation) |
| Sign-in option | Email, with the email address as the required attribute |
| MFA | `No MFA` |
| Account recovery | Email only |
| Password policy | Custom, requiring a number and at least one lowercase letter |
| Lambda functions | `DefineAuthFunction`, `AuthFunction` and `AuthChallengeResponseFunction` |
| Runtime | Python 3.13 |
| Execution role | `CognitoLambdaRole`, existing role |
| Test user | `jane@example.com`, email marked as verified, no invitation |
| Observability | Function logs in CloudWatch Logs |

**Trigger sequence**

| Order | Cognito trigger | Lambda function | Code | Test event |
|---|---|---|---|---|
| 1 | Define auth challenge | `DefineAuthFunction` | [`LambdaDefineAuthChallenge.py`](docs/codes/LambdaDefineAuthChallenge.py) | [`tDefineAuthFunction.json`](docs/codes/tDefineAuthFunction.json) |
| 2 | Create auth challenge | `AuthFunction` | [`LambdaAuthChallenge.py`](docs/codes/LambdaAuthChallenge.py) | [`tAuthFunction.json`](docs/codes/tAuthFunction.json) |
| 3 | Verify auth challenge response | `AuthChallengeResponseFunction` | [`LambdaAuthChallengeResponse.py`](docs/codes/LambdaAuthChallengeResponse.py) | [`tAuthChallengeResponse.json`](docs/codes/tAuthChallengeResponse.json) |

---

## 🏗️ Architecture

```mermaid
flowchart LR
    USR["👤 User<br/>tries to sign in with email"] --> POOL["🔐 Cognito user pool<br/>custom_app"]
    POOL -- "1. DefineAuthChallenge" --> L1["λ DefineAuthFunction<br/>decides the next step"]
    POOL -- "2. CreateAuthChallenge" --> L2["λ AuthFunction<br/>generates the 6-digit code"]
    POOL -- "3. VerifyAuthChallengeResponse" --> L3["λ AuthChallengeResponseFunction<br/>compares answer and code"]
    POOL -- "challenge passed" --> TOK["🎟️ Tokens issued"]
    ROLE["🔑 CognitoLambdaRole"] -.-> L1
    ROLE -.-> L2
    ROLE -.-> L3
    L1 -.-> CWL["📈 CloudWatch Logs"]
    L2 -.-> CWL
    L3 -.-> CWL
```

I structured the flow with the user pool at the center and the three Lambda functions as triggers, called in sequence. When the user tries to sign in, Cognito invokes `DefineAuthFunction`, which on the first attempt answers that the next step is a custom challenge. It then calls `AuthFunction`, which generates a six-digit code and stores the expected answer in private parameters. Finally, it invokes `AuthChallengeResponseFunction`, which compares the typed code with the expected one. If they match, the flow returns to `DefineAuthFunction`, which authorizes issuing tokens. The dotted lines show the execution role shared by the functions and the logs sent to CloudWatch.

---

## ✅ Prerequisites

- Access to lab SPL-TF-100-SICOGN-1 on the AWS Skill Builder platform (started with *Start Lab* and opened with *Open Console*).
- The `CognitoLambdaRole` execution role, already provisioned by the environment.
- Basic notions of authentication, Lambda functions and reading logs in CloudWatch.
- Use restricted to the services the environment allows.

---

## 📊 Results

I documented this lab based on the checkpoints in the guide itself, since I did not attach screenshots. Each section shows what I configured and the result expected and confirmed at each checkpoint.

### 1. Amazon Cognito user pool

I created the user pool choosing the *Single-page application (SPA)* application type and the name `CustomAuthApp`, with email as the sign-in option and required attribute. The console showed an access denied error when applying the managed login branding, which the guide says to ignore. I then renamed the pool to `custom_app` and adjusted the policies:

| Setting | Value |
|---|---|
| Multi-factor authentication | `No MFA` |
| Account recovery | Delivery method: email only |
| Password policy | Custom mode, requiring a number and at least one lowercase letter |

The console confirmed with banners that the pool name and the password policy were updated.

### 2. DefineAuthChallenge trigger

Under Authentication > Extensions, I added a Lambda trigger of the *Custom authentication* type for *Define auth challenge* and created the `DefineAuthFunction` function in the Lambda console: Python 3.13 runtime and the existing `CognitoLambdaRole` execution role. After deploying the code, I went back to Cognito, refreshed the function list, selected the function and added the trigger.

The code is in [`LambdaDefineAuthChallenge.py`](docs/codes/LambdaDefineAuthChallenge.py). The function looks at the event's session history (`session`) and decides where the flow goes:

| Session state | Function response |
|---|---|
| Empty session (first attempt) | Starts the challenge: `challengeName` `CUSTOM_CHALLENGE`, no failure and no tokens issued |
| One entry with the challenge passed | Completes: `issueTokens` true and `failAuthentication` false |
| Any other case | Denies: `failAuthentication` true and `issueTokens` false |

### 3. CreateAuthChallenge trigger

I repeated the process for *Create auth challenge*, with the `AuthFunction` function (Python 3.13, `CognitoLambdaRole`), and attached it to the user pool.

The code is in [`LambdaAuthChallenge.py`](docs/codes/LambdaAuthChallenge.py). When the trigger is `CreateAuthChallenge_Authentication`, the function generates a random six-digit code and builds the challenge response in two parts: a public parameter, with the message asking for the code that the user sees, and private parameters, with the expected answer (`answer`) and a `timestamp`, which only Cognito and the functions can see. It also logs the user's email and the generated code, a practice the code itself marks as unsuitable for production.

### 4. VerifyAuthChallengeResponse trigger

Finally, I created the `AuthChallengeResponseFunction` function (Python 3.13, `CognitoLambdaRole`) for the *Verify auth challenge response* trigger and attached it to the user pool.

The code is in [`LambdaAuthChallengeResponse.py`](docs/codes/LambdaAuthChallengeResponse.py). For the `VerifyAuthChallengeResponse_Authentication` trigger, the function reads the answer the user submitted (`challengeAnswer`) and the expected answer stored in the private parameters (`answer`), compares the two and returns `answerCorrect` true or false, logging the result.

### 5. Test user

Under User management, I created a test user without sending an invitation, with the email `jane@example.com` marked as verified and a password I set manually. The console showed the success banner and a new row in the users list.

### 6. DefineAuthFunction test

In the `DefineAuthFunction` function, I opened the Test tab and used the event from the file [`tDefineAuthFunction.json`](docs/codes/tDefineAuthFunction.json), which simulates the first login attempt (`triggerSource` `DefineAuthChallenge_Authentication` and an empty `session`). The green banner confirmed the successful run. In the CloudWatch log, the flow showed the received event and the message "Starting custom authentication challenge", indicating a new challenge was started and that the next step is the `AuthFunction` function.

### 7. AuthFunction test

In the `AuthFunction` function, I used the event from the file [`tAuthFunction.json`](docs/codes/tAuthFunction.json), which simulates creating the challenge for the user `jane@example.com` (`triggerSource` `CreateAuthChallenge_Authentication`). The run was successful and the log showed the received event, the message that a challenge was created for the user and the generated six-digit code. I copied that code, because it would be the correct answer used in the next test.

### 8. AuthChallengeResponseFunction test

In the `AuthChallengeResponseFunction` function, I used the event from the file [`tAuthChallengeResponse.json`](docs/codes/tAuthChallengeResponse.json), in which I replaced the `CHALLENGE_CODE` placeholder with the code generated in the previous test, both in `challengeAnswer` and in `answer`. The run was successful and the log recorded "Challenge verification result: True", showing that the typed code matches the expected one and that the authentication flow completes.

---

## 🔍 Validation

| Status | Item Tested | Observed Result |
|---|---|---|
| ✅ | User pool configured | `custom_app` renamed, no MFA, email recovery and custom password policy updated |
| ✅ | DefineAuthChallenge trigger | `DefineAuthFunction` deployed and attached to the user pool |
| ✅ | CreateAuthChallenge trigger | `AuthFunction` deployed and attached to the user pool |
| ✅ | VerifyAuthChallengeResponse trigger | `AuthChallengeResponseFunction` deployed and attached to the user pool |
| ✅ | Test user | `jane@example.com` created with verified email and no invitation |
| ✅ | Challenge start | `DefineAuthFunction` test run successfully and log "Starting custom authentication challenge" |
| ✅ | Code generation | `AuthFunction` test run successfully, with a six-digit code recorded in the log |
| ✅ | Answer verification | `AuthChallengeResponseFunction` test run successfully and result "Challenge verification result: True" |

---

## 💡 Key Takeaways

- 🔐 **I learned the Cognito custom authentication flow in practice:** three chained Lambda triggers (define, create and verify the challenge) replace the default password check with logic of my own.
- 🧭 **I understood the role of `DefineAuthChallenge` as the orchestrator:** it validates nothing, it just looks at the session history and decides whether to start the challenge, issue the tokens or deny access.
- 🔒 **I grasped the split between public and private parameters:** the user only sees the challenge message, while the expected answer stays in the private parameters, used only for verification.
- 🧪 **I noticed the value of testing each trigger in isolation:** with JSON events simulating what Cognito would send, I could validate one function at a time without completing a real sign-in.
- 📈 **I observed the role of CloudWatch Logs in validation:** it was through the logs that I confirmed the challenge start, the generated code and the verification result.
- 🛡️ **I noted a security point in the design:** the code is generated and only logged, not delivered to the user by email or SMS, and the code itself warns that this logging must be removed in production, where I would deliver the code through a secure channel.
- 🧠 **Relevance for the exam:** SAA-C03 tests application authentication and authorization; knowing that Cognito user pools handle sign-up and sign-in and that Lambda triggers let you customize the flow, along with using execution roles and logs, comes up often in security questions.

---

## ☁️ AWS Services Covered

<div align="center">

![Amazon Cognito](https://img.shields.io/badge/Amazon%20Cognito-DD344C?style=for-the-badge&logo=amazoncognito&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-FF9900?style=for-the-badge&logo=awslambda&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-E7157B?style=for-the-badge&logo=amazoncloudwatch&logoColor=white) ![IAM](https://img.shields.io/badge/IAM-DD344C?style=for-the-badge)

</div>

| Service | Role in the Lab |
|---|---|
| 🔐 **Amazon Cognito** | `custom_app` user pool that orchestrates the custom authentication flow and holds the test user |
| λ **AWS Lambda** | Three functions that define, create and verify the authentication challenge |
| 📈 **Amazon CloudWatch** | Receives each function's logs, used to validate the flow |
| 🔑 **AWS IAM** | `CognitoLambdaRole` execution role, used by the three functions |

---

## 👤 Author

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Optional lab completed on the AWS Skill Builder platform 🚀</p>
