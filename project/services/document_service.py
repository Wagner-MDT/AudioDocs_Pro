import os
import re
import fitz  # PyMuPDF
from docx import Document
from project.utils.logger import logger

class DocumentService:
    """Serviço responsável por extrair e pré-processar texto de documentos."""
    
    def extract_text(self, file_path: str) -> str:
        ext = os.path.splitext(file_path)[1].lower()
        text = ""
        
        try:
            if ext == '.pdf':
                text = self._extract_from_pdf(file_path)
            elif ext in ['.docx', '.doc']:
                text = self._extract_from_docx(file_path)
            elif ext == '.txt':
                with open(file_path, 'r', encoding='utf-8') as f:
                    text = f.read()
            else:
                raise ValueError(f"Formato não suportado: {ext}")
            
            return self._preprocess_text(text)
        except Exception as e:
            logger.error(f"Erro na extração de texto de {file_path}: {e}")
            raise e

    def _extract_from_pdf(self, file_path: str) -> str:
        logger.info(f"Extraindo texto do PDF: {file_path}")
        text_blocks = []
        doc = fitz.open(file_path)
        
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            # Extrai blocos para preservar estrutura básica
            blocks = page.get_text("blocks")
            for block in blocks:
                if block[6] == 0:  # 0 indica que é um bloco de texto
                    text_blocks.append(block[4])
                    
        return "\n".join(text_blocks)

    def _extract_from_docx(self, file_path: str) -> str:
        logger.info(f"Extraindo texto do Word: {file_path}")
        doc = Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs if para.text.strip()])

    def _preprocess_text(self, text: str) -> str:
        # Remover URLs
        text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
        # Remover espaços duplicados e tabulações
        text = re.sub(r'\s+', ' ', text)
        # Limpeza de caracteres anormais
        text = text.replace('\x00', '')
        return text.strip()