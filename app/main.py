from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
import pytesseract
from PIL import Image
import io

app = FastAPI(
    title="OCR API",
    description="API para extração de texto de imagens (OCR) usando Tesseract",
    version="1.0.0"
)

@app.get("/")
def read_root():
    return {"message": "OCR API está online! Acesse /docs para a interface interativa de testes."}

@app.post("/ocr")
async def perform_ocr(file: UploadFile = File(...)):

    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="O arquivo enviado deve ser uma imagem.")
    
        image_bytes = await file.read()
        
        image = Image.open(io.BytesIO(image_bytes))
        
        text = pytesseract.image_to_string(image, lang="por")
        
        return JSONResponse(content={
            "filename": file.filename,
            "text": text.strip()
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao processar imagem: {str(e)}")
