# Monitor de Serviços (Full-Stack App)

Aplicação web full-stack containerizada composta por um frontend estático em HTML/CSS/JS puro, uma API REST em Python com FastAPI e um proxy reverso Nginx orquestrados via Docker Compose.

## Arquitetura

- **Nginx (`nginx/`)**: Atua como ponto de entrada único na porta `8080`, roteando requisições `/api/*` para o backend e `/` para o frontend.
- **Frontend (`frontend/`)**: Interface responsiva construída apenas com HTML e CSS puros (servida via Nginx Alpine), consumindo a API do backend.
- **Backend (`backend/`)**: API REST em Python 3.12 com FastAPI e Uvicorn, expondo endpoints de healthcheck e métricas de status dos serviços.

## Estrutura do Projeto

```text
fullstack-app/
├── README.md
├── docker-compose.yml
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
├── frontend/
│   ├── Dockerfile
│   └── index.html
└── nginx/
    ├── Dockerfile
    └── nginx.conf
```

## Como Executar

### Pré-requisitos
- Docker e Docker Compose instalados.

### Subir a aplicação
Na raiz do projeto (`fullstack-app/`), execute:

```bash
docker-compose up --build -d
```

### Acessar
- **Interface Web:** http://localhost:8080
- **API Status (JSON):** http://localhost:8080/api/status
- **Healthcheck:** http://localhost:8080/api/health
- **Documentação Interativa (Swagger UI):** http://localhost:8080/docs (caso habilite o roteamento no Nginx)

### Encerrar a aplicação
```bash
docker-compose down
```
