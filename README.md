# API de Cálculo de Distância - MVP Desenvolvimento Back-End Avançado

## Descrição do Projeto

A API de Cálculo de Distância é um microsserviço especializado em calcular distâncias geográficas entre coordenadas utilizando a fórmula de Haversine. Este serviço faz parte de um sistema maior de consulta de endereços e é projetado para ser consumido por outras APIs que necessitam de cálculos geográficos precisos.

O microsserviço mantém um histórico completo de todos os cálculos realizados e fornece estatísticas de uso, demonstrando conceitos avançados de arquitetura de microsserviços, separação de responsabilidades e especialização de serviços.

## Funcionalidades

### Rotas Disponíveis

- `GET /calculos` - Listar histórico de cálculos realizados
- `POST /calculos/distancia` - Calcular distância entre coordenadas
- `GET /calculos/estatisticas` - Obter estatísticas de uso
- `DELETE /calculos/{id}` - Deletar cálculo do histórico

### Características Técnicas

- **Algoritmo**: Fórmula de Haversine para cálculo de distâncias esféricas
- **Precisão**: Resultados em quilômetros com 2 casas decimais
- **Validação**: Validação rigorosa de coordenadas geográficas
- **Histórico**: Armazenamento persistente de todos os cálculos
- **Estatísticas**: Métricas automáticas de uso e performance

## Tecnologias Utilizadas

- **Linguagem**: Python 3.11+
- **Framework**: FastAPI
- **Banco de Dados**: SQLite
- **ORM**: SQLAlchemy
- **Validação**: Pydantic
- **Containerização**: Docker

## Instruções de Instalação

### Pré-requisitos

- Python 3.11 ou superior
- Docker (opcional)

### Opção 1: Execução Local

1. **Clone o repositório**:
   ```bash
   git clone <url-do-repositorio>
   cd mvp-distance-calculator
   ```

2. **Instale as dependências**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute a aplicação**:
   ```bash
   python -m uvicorn app.main:app --host 0.0.0.0 --port 8001
   ```

4. **Acesse a API**:
   - API: http://localhost:8001
   - Documentação: http://localhost:8001/docs

### Opção 2: Execução com Docker

1. **Construa a imagem**:
   ```bash
   docker build -t distance-calculator .
   ```

2. **Execute o container**:
   ```bash
   docker run -p 8001:8001 distance-calculator
   ```

## Comandos de Inicialização

### Desenvolvimento
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8001 --reload
```

### Produção
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8001
```

## Exemplos de Uso

### 1. Calcular Distância
```bash
curl -X POST http://localhost:8001/calculos/distancia \
  -H "Content-Type: application/json" \
  -d '{
    "lat1": -23.5505,
    "lon1": -46.6333,
    "lat2": -22.9068,
    "lon2": -43.1729
  }'
```

**Resposta**:
```json
{
  "distancia_km": 360.75
}
```

### 2. Listar Histórico
```bash
curl http://localhost:8001/calculos
```

### 3. Obter Estatísticas
```bash
curl http://localhost:8001/calculos/estatisticas
```

**Resposta**:
```json
{
  "total_calculos": 15,
  "distancia_media": 245.67,
  "distancia_maxima": 1250.45,
  "distancia_minima": 12.34
}
```

### 4. Deletar Cálculo
```bash
curl -X DELETE http://localhost:8001/calculos/1
```

## Estrutura do Projeto

```
mvp-distance-calculator/
├── app/
│   ├── __init__.py
│   ├── main.py          # Aplicação principal FastAPI
│   ├── models.py        # Modelos de dados
│   ├── database.py      # Configuração do banco
│   └── services.py      # Lógica de cálculo
├── Dockerfile           # Configuração do container
├── requirements.txt     # Dependências Python
└── README.md           # Este arquivo
```

## Modelos de Dados

### Cálculo de Distância
```python
{
    "id": int,
    "lat1": float,
    "lon1": float,
    "lat2": float,
    "lon2": float,
    "distancia_km": float,
    "created_at": datetime
}
```

### Estatísticas
```python
{
    "total_calculos": int,
    "distancia_media": float,
    "distancia_maxima": float,
    "distancia_minima": float
}
```

## Validações

### Coordenadas Geográficas

- **Latitude**: Deve estar entre -90 e 90 graus
- **Longitude**: Deve estar entre -180 e 180 graus
- **Formato**: Números decimais (float)

### Tratamento de Erros

- **400 Bad Request**: Coordenadas inválidas
- **404 Not Found**: Cálculo não encontrado
- **422 Unprocessable Entity**: Dados malformados

## Performance

- **Tempo de Resposta**: < 50ms para cálculos simples
- **Throughput**: Suporta centenas de requisições por segundo
- **Memória**: Baixo consumo de memória (~50MB)
- **Armazenamento**: Histórico persistente em SQLite

## Monitoramento

### Health Check
```bash
curl http://localhost:8001/health
```

### Métricas Disponíveis

- Total de cálculos realizados
- Distância média calculada
- Distâncias máxima e mínima
- Tempo de resposta médio

## Integração com Outros Serviços

Esta API é projetada para ser consumida por outros microsserviços. Exemplo de integração:

```python
import requests

def calcular_distancia(lat1, lon1, lat2, lon2):
    url = "http://localhost:8001/calculos/distancia"
    payload = {
        "lat1": lat1,
        "lon1": lon1,
        "lat2": lat2,
        "lon2": lon2
    }
    response = requests.post(url, json=payload)
    return response.json()["distancia_km"]
```

## Casos de Uso

1. **Sistemas de Delivery**: Calcular distância entre restaurante e cliente
2. **Aplicações de Transporte**: Estimar distâncias de viagem
3. **Sistemas Imobiliários**: Calcular proximidade entre imóveis
4. **Logística**: Otimização de rotas de entrega
5. **Aplicações de Fitness**: Tracking de distâncias percorridas

## Limitações

- Cálculo baseado em distância esférica (não considera relevo)
- Não considera rotas reais de trânsito
- Precisão limitada pela fórmula de Haversine
- Adequado para distâncias médias (< 1000km)

## Testes

Para executar os testes (quando implementados):

```bash
pytest
```

## Contribuição

Este projeto foi desenvolvido como MVP acadêmico. Para contribuições:

1. Fork o projeto
2. Crie uma branch para sua feature
3. Commit suas mudanças
4. Push para a branch
5. Abra um Pull Request

## Licença

Este projeto é desenvolvido para fins acadêmicos como parte da disciplina de Desenvolvimento Back-End Avançado.

## Autor

Rodrigo Albani Orphão.

---

