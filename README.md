# OCR API com FastAPI e Tesseract

## Pré-requisitos
- Docker instalado na sua máquina.

## Como Executar

### Usando Docker Compose
Para construir a imagem e iniciar o container, execute o seguinte comando na raiz do projeto:
```bash
docker compose up --build
```

## Como Testar a API

### 1. Interface Swagger Interativa (Recomendado)
Acesse no seu navegador: [http://localhost:8000/docs](http://localhost:8000/docs).
Lá você verá o endpoint `/ocr`. Clique em **"Try it out"**, anexe uma imagem de teste e clique em **"Execute"** para ver a resposta em tempo real.

### 2. Usando cURL (Terminal)
Substitua `caminho/para/imagem.jpg` pelo caminho real de uma imagem no seu computador:
```bash
curl -X POST "http://localhost:8000/ocr" -H "accept: application/json" -H "Content-Type: multipart/form-data" -F "file=@caminho/para/imagem.jpg"
```
