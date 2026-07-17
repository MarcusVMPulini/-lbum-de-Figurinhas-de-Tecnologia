# 🏆 Álbum de Figurinhas de Tecnologia (Full Stack)

Este projeto é um **Álbum de Figurinhas interativo de Tecnologia**. Ele foi desenvolvido com uma arquitetura de duas camadas, dividida entre uma API RESTful de alta performance no backend e uma interface rica e responsiva no frontend.

O sistema exibe figurinhas de personalidades marcantes da história da tecnologia (como Alan Turing, Ada Lovelace, Linus Torvalds) e permite que o usuário interaja com o álbum.

---

## 📁 Estrutura do Projeto

O repositório está dividido em duas partes principais:

*   **`/backend`**: Servidor FastAPI em Python encarregado de listar as figurinhas disponíveis e entregar os arquivos de imagem dinamicamente.
*   **`/frontend`**: Interface visual construída com HTML, CSS e JavaScript que consome os endpoints do servidor e renderiza o álbum interativo na tela.

---

## 🚀 Principais Funcionalidades

*   ⚡ **API de Alta Performance**: Criada utilizando o framework moderno FastAPI.
*   🌐 **CORS Habilitado**: Middleware configurado no backend para permitir conexões de qualquer domínio de frontend.
*   📁 **Busca Dinâmica de Imagens**: Endpoint `/figurinhas/{id}/imagem` que faz a correspondência automática de padrões de arquivos no disco usando a biblioteca `glob` do Python.
*   💻 **Interface Responsiva**: Frontend dinâmico que exibe as figurinhas ativas no álbum e atualiza seu estado conforme as imagens são encontradas.

---

## 🛠️ Tecnologias Utilizadas

*   **Backend**: Python, FastAPI, Uvicorn, Glob.
*   **Frontend**: HTML5, CSS3, JavaScript (Vanilla).

---

## 📦 Como Executar o Projeto Localmente

### 1. Pré-requisitos
Certifique-se de ter o **Python 3** instalado em sua máquina.

### 2. Executando o Backend
Abra o seu terminal na pasta do projeto e navegue até a pasta do servidor:
```bash
cd backend
```

Crie e ative um ambiente virtual:
```bash
# Criar ambiente virtual
python -m venv .venv

# Ativar no Windows (PowerShell):
.venv\Scripts\Activate.ps1

# Ativar no Linux/macOS:
source .venv/bin/activate
```

Instale as dependências necessárias:
```bash
pip install fastapi uvicorn
```

Inicie o servidor de desenvolvimento:
```bash
uvicorn main:app --reload
```
O backend estará rodando em: `http://127.0.0.1:8000`
Você pode acessar a documentação interativa da API (Swagger) em: `http://127.0.0.1:8000/docs`

### 3. Executando o Frontend
1. Navegue até a pasta `/frontend`.
2. Abra o arquivo `index.html` diretamente em seu navegador (ou clique com o botão direito e selecione "Open with Live Server" caso utilize o VS Code).
3. A interface web se conectará automaticamente à API local para carregar os dados e as figurinhas!
