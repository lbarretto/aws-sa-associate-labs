"""
============================================
JOGO DA MEMÓRIA - AWS LAMBDA
============================================
Esta função lida com as requisições da API para:
- Salvar resultado de uma partida
- Buscar ranking
- Buscar histórico de um jogador
     
Ela é invocada pelo API Gateway e acessa o DynamoDB.
"""
     
import json
import boto3
import uuid
import time
from datetime import datetime, timezone
from decimal import Decimal
     
# Inicializar cliente do DynamoDB
dynamodb = boto3.resource('dynamodb')
TABELA_NOME = 'MemoryGameResults-lucasbarretto'  # TODO: Altere se sua tabela tiver outro nome
tabela = dynamodb.Table(TABELA_NOME)
     
# Headers CORS para permitir requisições do frontend
HEADERS = {
    'Content-Type': 'application/json',
    'Access-Control-Allow-Origin': '*',  # Em produção, restrinja ao domínio do S3
    'Access-Control-Allow-Methods': 'GET,POST,OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type'
}
     
def lambda_handler(event, context):
    """
    Função principal invocada pelo API Gateway.
    
    O 'event' contém informações sobre a requisição HTTP:
    - httpMethod: método HTTP (GET, POST, etc.)
    - path: caminho do recurso (ex: /resultado, /ranking)
    - body: corpo da requisição (para POST)
    - pathParameters: parâmetros de caminho (ex: {nome})
    """
    
    http_method = event.get('httpMethod', '')
    path = event.get('path', '')
    
    print(f"Evento recebido: {http_method} {path}")
    
    try:
        # Roteamento baseado no método e caminho
        if http_method == 'POST' and path == '/resultado':
            return salvar_resultado(event)
        elif http_method == 'GET' and path == '/ranking':
            return buscar_ranking(event)
        elif http_method == 'GET' and path.startswith('/jogador/'):
            return buscar_jogador(event)
        elif http_method == 'OPTIONS':
            # Resposta para preflight CORS
            return {
                'statusCode': 200,
                'headers': HEADERS,
                'body': json.dumps({'message': 'OK'})
            }
        else:
            return {
                'statusCode': 404,
                'headers': HEADERS,
                'body': json.dumps({'erro': 'Rota não encontrada'})
            }
    except Exception as e:
        print(f"Erro: {str(e)}")
        return {
            'statusCode': 500,
            'headers': HEADERS,
            'body': json.dumps({'erro': 'Erro interno do servidor'})
        }
     
def salvar_resultado(event):
    """
    Salva o resultado de uma partida no DynamoDB.
    
    Espera receber no body:
    {
        "playerName": "João",
        "score": 850,
        "attempts": 15,
        "time": 73,
        "pairs": 6
    }
    """
    
    # Extrair dados do corpo da requisição
    body = json.loads(event.get('body', '{}'))
    
    # Validar dados
    player_name = body.get('playerName')
    score = body.get('score')
    attempts = body.get('attempts')
    tempo = body.get('time')
    pairs = body.get('pairs')
    
    if not player_name or score is None or attempts is None or tempo is None:
        return {
            'statusCode': 400,
            'headers': HEADERS,
            'body': json.dumps({'erro': 'Dados incompletos. Campos obrigatórios: playerName, score, attempts, time, pairs'})
        }
    
    # Gerar identificadores
    player_id = gerar_player_id(player_name)  # Poderia ser um UUID, mas usamos nome como base para simplificar
    game_id = str(uuid.uuid4())
    created_at = datetime.now(timezone.utc).isoformat()
    
    # Criar item para o DynamoDB
    item = {
        'playerId': player_id,
        'gameId': game_id,
        'playerName': player_name,
        'score': Decimal(str(score)),  # DynamoDB requer Decimal para números
        'attempts': int(attempts),
        'time': int(tempo),
        'pairs': int(pairs),
        'createdAt': created_at
    }
    
    # Gravar no DynamoDB
    tabela.put_item(Item=item)
    
    print(f"Resultado salvo: {item}")
    
    return {
        'statusCode': 200,
        'headers': HEADERS,
        'body': json.dumps({
            'message': 'Resultado salvo com sucesso',
            'gameId': game_id,
            'playerId': player_id
        })
    }
     
def buscar_ranking(event):
    """
    Retorna os 10 melhores resultados (maior pontuação).
    """
    
    # Scan na tabela para buscar todos os itens
    # Em produção, considere usar um índice secundário para melhor performance
    response = tabela.scan(
        Limit=100  # Limita para evitar custos altos
    )
    
    itens = response.get('Items', [])
    
    # Ordenar por score decrescente
    itens_ordenados = sorted(itens, key=lambda x: float(x.get('score', 0)), reverse=True)
    
    # Pegar top 10
    top_10 = itens_ordenados[:10]
    
    # Formatar resposta
    ranking = []
    for item in top_10:
        ranking.append({
            'playerName': item.get('playerName'),
            'score': float(item.get('score', 0)),
            'attempts': int(item.get('attempts', 0)),
            'time': int(item.get('time', 0))
        })
    
    return {
        'statusCode': 200,
        'headers': HEADERS,
        'body': json.dumps({'ranking': ranking})
    }
     
def buscar_jogador(event):
    """
    Retorna o histórico de um jogador específico.
    
    O nome do jogador vem no path: /jogador/{nome}
    """
    
    # Extrair nome do path
    path = event.get('path', '')
    nome = path.split('/')[-1]
    
    # Decodificar caracteres especiais (ex: %20 para espaço)
    from urllib.parse import unquote
    nome = unquote(nome)
    
    if not nome:
        return {
            'statusCode': 400,
            'headers': HEADERS,
            'body': json.dumps({'erro': 'Nome do jogador não fornecido'})
        }
    
    player_id = gerar_player_id(nome)
    
    # Query no DynamoDB usando partition key
    response = tabela.query(
        KeyConditionExpression=boto3.dynamodb.conditions.Key('playerId').eq(player_id),
        ScanIndexForward=False,  # Ordenar por sort key decrescente (mais recentes primeiro)
        Limit=10
    )
    
    itens = response.get('Items', [])
    
    # Formatar resultados
    resultados = []
    for item in itens:
        resultados.append({
            'playerName': item.get('playerName'),
            'score': float(item.get('score', 0)),
            'attempts': int(item.get('attempts', 0)),
            'time': int(item.get('time', 0)),
            'pairs': int(item.get('pairs', 0)),
            'createdAt': item.get('createdAt')
        })
    
    return {
        'statusCode': 200,
        'headers': HEADERS,
        'body': json.dumps({'resultados': resultados})
    }
     
def gerar_player_id(nome):
    """
    Gera um ID para o jogador baseado no nome.
    Em produção, use um UUID ou email como identificador real.
    """
    import hashlib
    return hashlib.md5(nome.lower().encode()).hexdigest()