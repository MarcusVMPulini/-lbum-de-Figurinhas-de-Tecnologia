from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
import glob

app = FastAPI()

# 1. Configure o middleware CORS para aceitar requisições de qualquer origem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Defina caminhos absolutos para a pasta de imagens usando:
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")

# 3. Crie uma lista chamada 'figurinhas' com as 30 figurinhas,
# cada uma com: id, nome, categoria, imagem_url
# O imagem_url deve apontar para "/figurinhas/{id}/imagem"
# Comente as figurinhas que ainda não estão disponíveis (ex: ids 3, 4, 5 ... )
# Deixe ativas apenas as figurinhas cujas imagens existem na pasta figurinhas/
figurinhas = [
    {
        "id": 1,
        "nome": "Alan Turing",
        "categoria": "IA",
        "imagem_url": "/figurinhas/1/imagem"
    },
    {
        "id": 2,
        "nome": "John McCarthy",
        "categoria": "IA",
        "imagem_url": "/figurinhas/2/imagem"
    },
    {
        "id": 3,
        "nome": "Sam Altman",
        "categoria": "IA",
        "imagem_url": "/figurinhas/3/imagem"
    },
    {
        "id": 4,
        "nome": "Geoffrey Hinton",
        "categoria": "IA",
        "imagem_url": "/figurinhas/4/imagem"
    },
    {
        "id": 5,
        "nome": "Yann LeCun",
        "categoria": "IA",
        "imagem_url": "/figurinhas/5/imagem"
    },
    {
        "id": 6,
        "nome": "Guido van Rossum",
        "categoria": "Linguagens",
        "imagem_url": "/figurinhas/6/imagem"
    },
    {
        "id": 7,
        "nome": "Tim Berners-Lee",
        "categoria": "Web",
        "imagem_url": "/figurinhas/7/imagem"
    },
    {
        "id": 8,
        "nome": "Ray Kurzweil",
        "categoria": "IA",
        "imagem_url": "/figurinhas/8/imagem"
    },
    {
        "id": 9,
        "nome": "Travis Oliphant",
        "categoria": "Ciência de Dados",
        "imagem_url": "/figurinhas/9/imagem"
    },
    {
        "id": 10,
        "nome": "Wes McKinney",
        "categoria": "Ciência de Dados",
        "imagem_url": "/figurinhas/10/imagem"
    },
    {
        "id": 11,
        "nome": "Edgar F. Codd",
        "categoria": "Banco de Dados",
        "imagem_url": "/figurinhas/11/imagem"
    },
    {
        "id": 12,
        "nome": "Larry Page",
        "categoria": "Web",
        "imagem_url": "/figurinhas/12/imagem"
    },
    {
        "id": 13,
        "nome": "Michael Stonebraker",
        "categoria": "Banco de Dados",
        "imagem_url": "/figurinhas/13/imagem"
    },
    {
        "id": 14,
        "nome": "Salvatore Sanfilippo",
        "categoria": "Banco de Dados",
        "imagem_url": "/figurinhas/14/imagem"
    },
    {
        "id": 15,
        "nome": "Eliot Horowitz",
        "categoria": "Banco de Dados",
        "imagem_url": "/figurinhas/15/imagem"
    },
    {
        "id": 16,
        "nome": "Linus Torvalds",
        "categoria": "Sistemas Operacionais",
        "imagem_url": "/figurinhas/16/imagem"
    },
    {
        "id": 17,
        "nome": "Dennis Ritchie",
        "categoria": "Sistemas Operacionais",
        "imagem_url": "/figurinhas/17/imagem"
    },
    {
        "id": 18,
        "nome": "Richard Stallman",
        "categoria": "Software Livre",
        "imagem_url": "/figurinhas/18/imagem"
    },
    {
        "id": 19,
        "nome": "Bill Gates",
        "categoria": "Sistemas Operacionais",
        "imagem_url": "/figurinhas/19/imagem"
    },
    {
        "id": 20,
        "nome": "Steve Jobs",
        "categoria": "Sistemas Operacionais",
        "imagem_url": "/figurinhas/20/imagem"
    },
    {
        "id": 21,
        "nome": "Paulo Silveira",
        "categoria": "Educação / Tech",
        "imagem_url": "/figurinhas/21/imagem"
    },
    {
        "id": 22,
        "nome": "Guilherme Silveira",
        "categoria": "Educação / Tech",
        "imagem_url": "/figurinhas/22/imagem"
    },
    {
        "id": 23,
        "nome": "Gustavo Guanabara",
        "categoria": "Educação / Tech",
        "imagem_url": "/figurinhas/23/imagem"
    },
    {
        "id": 24,
        "nome": "Mauricio Aniche",
        "categoria": "Educação / Tech",
        "imagem_url": "/figurinhas/24/imagem"
    },
    {
        "id": 25,
        "nome": "André Santana",
        "categoria": "Educação / Tech",
        "imagem_url": "/figurinhas/25/imagem"
    },
    {
        "id": 26,
        "nome": "Guilherme Lima",
        "categoria": "Educação / Tech",
        "imagem_url": "/figurinhas/26/imagem"
    },
    {
        "id": 27,
        "nome": "Giovanna Moeller",
        "categoria": "Educação / Tech",
        "imagem_url": "/figurinhas/27/imagem"
    },
    {
        "id": 28,
        "nome": "Vinicius Dias",
        "categoria": "Educação / Tech",
        "imagem_url": "/figurinhas/28/imagem"
    },
    {
        "id": 29,
        "nome": "Rafaella Ballerini",
        "categoria": "Educação / Tech",
        "imagem_url": "/figurinhas/29/imagem"
    },
    {
        "id": 30,
        "nome": "Marcus Vinicius",
        "categoria": "Estudante de Tecnologia",
        "imagem_url": "/figurinhas/30/imagem"
    }
]

# 4. Crie o endpoint GET "/figurinhas" que retorna a lista
@app.get("/figurinhas")
def listar_figurinhas():
    return figurinhas

# 5. Crie o endpoint GET "/figurinhas/{id}/imagem" que:
# - Usa glob para encontrar o arquivo com prefixo "{id:02d} [!0-9]*" na pasta figurinhas/
# - Retorna 404 se nao encontrar
# - Retorna FileResponse com o arquivo encontrado
@app.get("/figurinhas/{id}/imagem")
def obter_imagem(id: int):
    # O padrão solicitado na especificação é "{id:02d} [!0-9]*".
    # No entanto, os arquivos reais na pasta não possuem espaço (ex: "01-alan-turing.jpg").
    # Para máxima compatibilidade e exatidão com os requisitos, buscamos ambos os formatos:
    # 1. Com espaço: "{id:02d} [!0-9]*"
    # 2. Sem espaço: "{id:02d}[!0-9]*"
    prefixo_com_espaco = f"{id:02d} [!0-9]*"
    prefixo_sem_espaco = f"{id:02d}[!0-9]*"
    
    caminho_com_espaco = os.path.join(PASTA_IMAGENS, prefixo_com_espaco)
    caminho_sem_espaco = os.path.join(PASTA_IMAGENS, prefixo_sem_espaco)
    
    arquivos = glob.glob(caminho_com_espaco) + glob.glob(caminho_sem_espaco)
    
    if not arquivos:
        raise HTTPException(status_code=404, detail="Figurinha não encontrada")
        
    return FileResponse(arquivos[0])
