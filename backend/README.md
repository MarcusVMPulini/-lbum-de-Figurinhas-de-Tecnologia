# 🏆 API de Álbum de Figurinhas - Backend

Este é o servidor de backend desenvolvido em Python com **FastAPI** para gerenciar e servir figurinhas e imagens dinamicamente para um álbum de figurinhas de tecnologia.

## 🚀 Funcionalidades

- **CORS Habilitado**: Configurado para aceitar requisições de qualquer origem, facilitando a integração com o frontend.
- **Lista de Figurinhas**: Endpoint para listar todas as figurinhas cadastradas.
- **Serviço de Imagens Dinâmico**: Endpoint que utiliza correspondência de padrões (`glob`) para buscar e retornar os arquivos de imagem das figurinhas a partir do ID no formato correto.

## 🛠️ Tecnologias Utilizadas

- **Python 3**
- **FastAPI**
- **Uvicorn** (Servidor ASGI de alta performance)

## 📦 Como Executar o Projeto Localmente

1. **Clone o repositório:**
   ```bash
   git clone <link-do-seu-repositorio>
   cd <nome-do-diretorio>
   ```

2. **Crie e ative um ambiente virtual:**
   ```bash
   python -m venv .venv
   # No Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # No Linux/macOS:
   source .venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install fastapi uvicorn
   ```

4. **Execute o servidor:**
   ```bash
   uvicorn main:app --reload
   ```

O servidor estará rodando em `http://127.0.0.1:8000`. 

## 🗺️ Rotas Disponíveis

- `GET /figurinhas` - Retorna a lista em formato JSON com todas as figurinhas disponíveis.
- `GET /figurinhas/{id}/imagem` - Retorna o arquivo de imagem correspondente ao ID informado (retorna status `404` se o ID não possuir imagem).
- `GET /docs` - Documentação interativa da API gerada automaticamente pelo FastAPI (Swagger).
