<div align="center">

<h1>🔐 Autenticação Personalizada com Amazon Cognito</h1>

**Laboratório prático: fluxo de login com desafio personalizado usando um grupo de usuários do Cognito e três gatilhos AWS Lambda**

![Amazon Cognito](https://img.shields.io/badge/Amazon%20Cognito-Security-DD344C?style=flat-square&logo=amazoncognito&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-Compute-FF9900?style=flat-square&logo=awslambda&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-Monitoring-E7157B?style=flat-square&logo=amazoncloudwatch&logoColor=white) ![IAM](https://img.shields.io/badge/IAM-Security-DD344C?style=flat-square) ![Tema](https://img.shields.io/badge/Tema-Autentica%C3%A7%C3%A3o%20Personalizada-2E7D32?style=flat-square) ![Status](https://img.shields.io/badge/Status-Conclu%C3%ADdo-2E7D32?style=flat-square)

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

Neste laboratório, eu implementei um fluxo de autenticação personalizado no Amazon Cognito. Em vez de usar apenas o login padrão com usuário e senha, configurei o grupo de usuários para apresentar um desafio extra: um código de verificação de seis dígitos gerado a cada tentativa de entrada. Quem conduz esse fluxo são três funções AWS Lambda ligadas ao grupo de usuários como gatilhos, cada uma com um papel bem definido: decidir o próximo passo, criar o desafio e verificar a resposta.

Depois de montar as três funções, criei um usuário de teste e validei cada gatilho de forma isolada, usando eventos de teste e lendo as mensagens que cada função gravou nos logs do Amazon CloudWatch.

> 💬 *Aprendi na prática que o Cognito permite trocar a lógica de login por código meu: ele orquestra o fluxo, e as funções Lambda decidem o desafio e se a resposta está correta.*

---

## 🎯 Objetivos

1. 🔐 Configurar um grupo de usuários do Amazon Cognito para um fluxo de autenticação personalizado.
2. λ Criar as três funções Lambda do fluxo (`DefineAuthChallenge`, `CreateAuthChallenge` e `VerifyAuthChallengeResponse`) e associá-las como gatilhos.
3. 👤 Criar um usuário de teste no grupo de usuários.
4. 🧪 Testar cada função com um evento JSON próprio.
5. 📈 Validar o comportamento do fluxo pelos logs do Amazon CloudWatch.

---

## 🧩 Cenário

Eu precisava substituir o login padrão por um desafio personalizado, sem depender de um serviço externo de autenticação. O fluxo do Cognito para isso usa três gatilhos Lambda que trabalham em sequência: o primeiro decide qual será o passo seguinte, o segundo cria o desafio com sua resposta esperada e o terceiro compara a resposta do usuário com a esperada.

| Parâmetro | Valor |
|---|---|
| Plataforma | AWS Skill Builder (SPL-TF-100-SICOGN-1) |
| Região AWS | A definida pelo ambiente do laboratório (não alterada) |
| Tipo de aplicativo | Aplicativo de página única (SPA), chamado `CustomAuthApp` |
| Grupo de usuários | `custom_app` (renomeado depois da criação) |
| Opção de entrada | E-mail, com o endereço de e-mail como atributo obrigatório |
| MFA | `No MFA` |
| Recuperação de conta | Somente por e-mail |
| Política de senha | Personalizada, exigindo um número e pelo menos uma letra minúscula |
| Funções Lambda | `DefineAuthFunction`, `AuthFunction` e `AuthChallengeResponseFunction` |
| Runtime | Python 3.13 |
| Perfil de execução | `CognitoLambdaRole`, perfil existente |
| Usuário de teste | `jane@example.com`, e-mail marcado como verificado, sem convite |
| Observabilidade | Logs das funções no CloudWatch Logs |

**Sequência dos gatilhos**

| Ordem | Gatilho do Cognito | Função Lambda | Código | Evento de teste |
|---|---|---|---|---|
| 1 | Definir desafio de autenticação | `DefineAuthFunction` | [`LambdaDefineAuthChallenge.py`](docs/codes/LambdaDefineAuthChallenge.py) | [`tDefineAuthFunction.json`](docs/codes/tDefineAuthFunction.json) |
| 2 | Criar desafio de autenticação | `AuthFunction` | [`LambdaAuthChallenge.py`](docs/codes/LambdaAuthChallenge.py) | [`tAuthFunction.json`](docs/codes/tAuthFunction.json) |
| 3 | Verificar resposta ao desafio de autenticação | `AuthChallengeResponseFunction` | [`LambdaAuthChallengeResponse.py`](docs/codes/LambdaAuthChallengeResponse.py) | [`tAuthChallengeResponse.json`](docs/codes/tAuthChallengeResponse.json) |

---

## 🏗️ Arquitetura

```mermaid
flowchart LR
    USR["👤 Usuário<br/>tenta entrar com o e-mail"] --> POOL["🔐 Grupo de usuários do Cognito<br/>custom_app"]
    POOL -- "1. DefineAuthChallenge" --> L1["λ DefineAuthFunction<br/>decide o próximo passo"]
    POOL -- "2. CreateAuthChallenge" --> L2["λ AuthFunction<br/>gera o código de 6 dígitos"]
    POOL -- "3. VerifyAuthChallengeResponse" --> L3["λ AuthChallengeResponseFunction<br/>compara resposta e código"]
    POOL -- "desafio aprovado" --> TOK["🎟️ Tokens emitidos"]
    ROLE["🔑 CognitoLambdaRole"] -.-> L1
    ROLE -.-> L2
    ROLE -.-> L3
    L1 -.-> CWL["📈 CloudWatch Logs"]
    L2 -.-> CWL
    L3 -.-> CWL
```

Eu estruturei o fluxo com o grupo de usuários no centro e as três funções Lambda como gatilhos, chamadas em sequência. Quando o usuário tenta entrar, o Cognito aciona `DefineAuthFunction`, que na primeira tentativa responde que o próximo passo é um desafio personalizado. Em seguida chama `AuthFunction`, que gera um código de seis dígitos e guarda a resposta esperada em parâmetros privados. Por fim, aciona `AuthChallengeResponseFunction`, que compara o código digitado com o esperado. Se estiverem iguais, o fluxo volta a `DefineAuthFunction`, que autoriza a emissão de tokens. As linhas pontilhadas mostram o perfil de execução compartilhado pelas funções e o envio dos logs ao CloudWatch.

---

## ✅ Pré-requisitos

- Acesso ao laboratório SPL-TF-100-SICOGN-1 na plataforma AWS Skill Builder (iniciado com *Start Lab* e aberto com *Open Console*).
- O perfil de execução `CognitoLambdaRole`, já provisionado pelo ambiente.
- Noções básicas de autenticação, funções Lambda e leitura de logs no CloudWatch.
- Uso restrito aos serviços liberados pelo ambiente.

---

## 📊 Resultado

Eu documentei este laboratório com base nos pontos de verificação do próprio roteiro, já que não anexei capturas de tela. Cada seção mostra o que configurei e o resultado esperado e confirmado em cada checkpoint.

### 1. Grupo de usuários do Amazon Cognito

Criei o grupo de usuários escolhendo o tipo de aplicativo *Aplicativo de página única (SPA)* e o nome `CustomAuthApp`, com o e-mail como opção de entrada e atributo obrigatório. O console exibiu um erro de acesso negado ao aplicar a marca do login gerenciado, que o roteiro manda ignorar. Em seguida renomeei o grupo para `custom_app` e ajustei as políticas:

| Configuração | Valor |
|---|---|
| Autenticação multifator | `No MFA` |
| Recuperação de conta | Método de entrega: somente e-mail |
| Política de senha | Modo personalizado, exigindo um número e pelo menos uma letra minúscula |

O console confirmou com banners que o nome do grupo e a política de senhas foram atualizados.

### 2. Gatilho DefineAuthChallenge

Em Autenticação > Extensões, adicionei um gatilho do Lambda do tipo *Autenticação personalizada* para *Definir desafio de autenticação* e criei a função `DefineAuthFunction` no console do Lambda: runtime Python 3.13 e perfil de execução existente `CognitoLambdaRole`. Depois de implantar o código, voltei ao Cognito, atualizei a lista de funções, selecionei a função e adicionei o gatilho.

O código está em [`LambdaDefineAuthChallenge.py`](docs/codes/LambdaDefineAuthChallenge.py). A função olha o histórico da sessão (`session`) do evento e decide o rumo do fluxo:

| Situação da sessão | Resposta da função |
|---|---|
| Sessão vazia (primeira tentativa) | Inicia o desafio: `challengeName` `CUSTOM_CHALLENGE`, sem falha e sem emitir tokens |
| Uma entrada com o desafio aprovado | Conclui: `issueTokens` verdadeiro e `failAuthentication` falso |
| Qualquer outro caso | Nega: `failAuthentication` verdadeiro e `issueTokens` falso |

### 3. Gatilho CreateAuthChallenge

Repeti o processo para *Criar desafio de autenticação*, com a função `AuthFunction` (Python 3.13, `CognitoLambdaRole`), e a associei ao grupo de usuários.

O código está em [`LambdaAuthChallenge.py`](docs/codes/LambdaAuthChallenge.py). Quando o gatilho é `CreateAuthChallenge_Authentication`, a função gera um código aleatório de seis dígitos e monta a resposta do desafio em duas partes: um parâmetro público, com a mensagem pedindo o código que o usuário vê, e parâmetros privados, com a resposta esperada (`answer`) e um `timestamp`, que só o Cognito e as funções enxergam. Ela também registra no log o e-mail do usuário e o código gerado, uma prática que o próprio código marca como não adequada para produção.

### 4. Gatilho VerifyAuthChallengeResponse

Por fim, criei a função `AuthChallengeResponseFunction` (Python 3.13, `CognitoLambdaRole`) para o gatilho *Verificar resposta ao desafio de autenticação* e a associei ao grupo de usuários.

O código está em [`LambdaAuthChallengeResponse.py`](docs/codes/LambdaAuthChallengeResponse.py). Para o gatilho `VerifyAuthChallengeResponse_Authentication`, a função lê a resposta que o usuário enviou (`challengeAnswer`) e a resposta esperada guardada nos parâmetros privados (`answer`), compara as duas e devolve `answerCorrect` verdadeiro ou falso, registrando o resultado no log.

### 5. Usuário de teste

Em Gerenciamento de usuários, criei um usuário de teste sem enviar convite, com o e-mail `jane@example.com` marcado como verificado e uma senha definida manualmente por mim. O console exibiu o banner de sucesso e uma nova linha na lista de usuários.

### 6. Teste da DefineAuthFunction

Na função `DefineAuthFunction`, abri a guia Testar e usei o evento do arquivo [`tDefineAuthFunction.json`](docs/codes/tDefineAuthFunction.json), que simula a primeira tentativa de login (`triggerSource` `DefineAuthChallenge_Authentication` e `session` vazia). O banner verde confirmou a execução com sucesso. No log do CloudWatch, o fluxo mostrou o evento recebido e a mensagem "Starting custom authentication challenge", indicando que um novo desafio foi iniciado e que o próximo passo é a função `AuthFunction`.

### 7. Teste da AuthFunction

Na função `AuthFunction`, usei o evento do arquivo [`tAuthFunction.json`](docs/codes/tAuthFunction.json), que simula a criação do desafio para o usuário `jane@example.com` (`triggerSource` `CreateAuthChallenge_Authentication`). A execução foi bem-sucedida e o log trouxe o evento recebido, a mensagem de desafio criado para o usuário e o código de seis dígitos gerado. Copiei esse código, porque ele seria a resposta correta usada no teste seguinte.

### 8. Teste da AuthChallengeResponseFunction

Na função `AuthChallengeResponseFunction`, usei o evento do arquivo [`tAuthChallengeResponse.json`](docs/codes/tAuthChallengeResponse.json), no qual substituí o marcador `CHALLENGE_CODE` pelo código gerado no teste anterior, tanto em `challengeAnswer` quanto em `answer`. A execução foi bem-sucedida e o log registrou "Challenge verification result: True", mostrando que o código digitado confere com o esperado e que o fluxo de autenticação é concluído.

---

## 🔍 Validação

| Status | Item Testado | Resultado Observado |
|---|---|---|
| ✅ | Grupo de usuários configurado | `custom_app` renomeado, sem MFA, recuperação por e-mail e política de senha personalizada atualizada |
| ✅ | Gatilho DefineAuthChallenge | `DefineAuthFunction` implantada e associada ao grupo de usuários |
| ✅ | Gatilho CreateAuthChallenge | `AuthFunction` implantada e associada ao grupo de usuários |
| ✅ | Gatilho VerifyAuthChallengeResponse | `AuthChallengeResponseFunction` implantada e associada ao grupo de usuários |
| ✅ | Usuário de teste | `jane@example.com` criado com e-mail verificado e sem convite |
| ✅ | Início do desafio | Teste da `DefineAuthFunction` executado com sucesso e log "Starting custom authentication challenge" |
| ✅ | Geração do código | Teste da `AuthFunction` executado com sucesso, com código de seis dígitos registrado no log |
| ✅ | Verificação da resposta | Teste da `AuthChallengeResponseFunction` executado com sucesso e resultado "Challenge verification result: True" |

---

## 💡 Principais Aprendizados

- 🔐 **Aprendi na prática o fluxo de autenticação personalizada do Cognito:** três gatilhos Lambda encadeados (definir, criar e verificar o desafio) substituem a verificação padrão de senha por uma lógica minha.
- 🧭 **Compreendi o papel do `DefineAuthChallenge` como orquestrador:** ele não valida nada, só olha o histórico da sessão e decide se inicia o desafio, emite os tokens ou nega o acesso.
- 🔒 **Entendi a separação entre parâmetros públicos e privados:** o usuário vê só a mensagem do desafio, enquanto a resposta esperada fica nos parâmetros privados, usados apenas na verificação.
- 🧪 **Percebi o valor de testar cada gatilho isolado:** com eventos JSON simulando o que o Cognito enviaria, consegui validar uma função de cada vez, sem precisar completar um login real.
- 📈 **Observei o papel do CloudWatch Logs na validação:** foi pelos logs que confirmei o início do desafio, o código gerado e o resultado da verificação.
- 🛡️ **Notei um ponto de segurança do desenho:** o código é gerado e só registrado em log, sem ser entregue ao usuário por e-mail ou SMS, e o próprio código avisa que esse registro deve ser removido em produção, onde eu entregaria o código por um canal seguro.
- 🧠 **Relevância para a prova:** o SAA-C03 cobra autenticação e autorização de aplicações; saber que os grupos de usuários do Cognito cuidam do cadastro e do login e que gatilhos Lambda permitem personalizar o fluxo, além de usar perfis de execução e logs, aparece com frequência em questões de segurança.

---

## ☁️ Serviços Abordados

<div align="center">

![Amazon Cognito](https://img.shields.io/badge/Amazon%20Cognito-DD344C?style=for-the-badge&logo=amazoncognito&logoColor=white) ![AWS Lambda](https://img.shields.io/badge/AWS%20Lambda-FF9900?style=for-the-badge&logo=awslambda&logoColor=white) ![Amazon CloudWatch](https://img.shields.io/badge/Amazon%20CloudWatch-E7157B?style=for-the-badge&logo=amazoncloudwatch&logoColor=white) ![IAM](https://img.shields.io/badge/IAM-DD344C?style=for-the-badge)

</div>

| Serviço | Papel no Laboratório |
|---|---|
| 🔐 **Amazon Cognito** | Grupo de usuários `custom_app` que orquestra o fluxo de autenticação personalizado e guarda o usuário de teste |
| λ **AWS Lambda** | Três funções que definem, criam e verificam o desafio de autenticação |
| 📈 **Amazon CloudWatch** | Recebe os logs de cada função, usados para validar o fluxo |
| 🔑 **AWS IAM** | Perfil de execução `CognitoLambdaRole`, usado pelas três funções |

---

## 👤 Autor

**Lucas Barretto**

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Lucas%20Barretto-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/lucaspimentabarretto) [![GitHub](https://img.shields.io/badge/GitHub-lbarretto-232F3E?style=flat-square&logo=github&logoColor=white)](https://github.com/lbarretto)

---

<p align="center">Laboratório opcional realizado na plataforma AWS Skill Builder 🚀</p>
