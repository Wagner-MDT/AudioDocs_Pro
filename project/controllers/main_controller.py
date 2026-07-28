import os
import time
import asyncio
import threading
from project.config.config_manager import ConfigManager
from project.database.db_manager import DatabaseManager
from project.services.document_service import DocumentService
from project.services.tts_service import TTSService
from project.utils.logger import logger

class MainController:
    """Orquestra as interações entre a GUI e os Serviços (Domain)."""
    
    def __init__(self, view):
        self.view = view
        self.config = ConfigManager()
        self.db = DatabaseManager()
        self.doc_service = DocumentService()
        self.tts_service = TTSService()
        
        # Vozes suportadas no Edge TTS (Resumo)
        self.voices = {
            "PT-BR Masculino": "pt-BR-AntonioNeural",
            "PT-BR Feminino": "pt-BR-FranciscaNeural",
            "EN-US Masculino": "en-US-ChristopherNeural",
            "EN-US Feminino": "en-US-AriaNeural"
        }
        
    def process_file(self, file_path: str, voice_key: str, speed: str):
        if not file_path or not os.path.exists(file_path):
            self.view.show_error("Erro", "Arquivo inválido ou não selecionado.")
            return

        # Executa em uma thread separada para não travar a GUI
        threading.Thread(
            target=self._run_conversion_pipeline, 
            args=(file_path, voice_key, speed), 
            daemon=True
        ).start()

    def _run_conversion_pipeline(self, file_path: str, voice_key: str, speed: str):
        start_time = time.time()
        try:
            self.view.update_status("Extraindo texto do documento...")
            self.view.set_progress(0.1)
            
            # 1. Extração
            text = self.doc_service.extract_text(file_path)
            if not text:
                self.view.show_error("Erro", "Nenhum texto pôde ser extraído do arquivo.")
                self.view.reset_ui()
                return

            self.view.update_status(f"Texto extraído: {len(text)} caracteres. Iniciando IA de Voz...")
            
            # 2. Configurações de Saída
            voice = self.voices.get(voice_key, "pt-BR-AntonioNeural")
            output_dir = os.path.dirname(file_path)
            base_name = os.path.splitext(os.path.basename(file_path))[0]
            output_format = self.config.get("output_format")
            output_file = os.path.join(output_dir, f"{base_name}_audio.{output_format}")
            
            # Função de callback para a GUI
            def on_progress(p: float):
                # O progresso de extração vai até 10%, o TTS ocupa os 90% restantes
                real_progress = 0.1 + (p * 0.9)
                self.view.set_progress(real_progress)
                self.view.update_status(f"Convertendo para áudio... {int(p*100)}%")
                
            # 3. Execução Assíncrona do TTS dentro da Thread
            asyncio.run(self.tts_service.convert_text_to_audio(
                text=text,
                output_file=output_file,
                voice=voice,
                rate=speed,
                progress_callback=on_progress
            ))
            
            duration = time.time() - start_time
            
            # 4. Salvar Histórico
            self.db.add_history(base_name, voice_key, "Detectado", duration)
            self.config.save_config("last_voice", voice_key)
            
            self.view.update_status("Conversão finalizada com sucesso!")
            self.view.set_progress(1.0)
            self.view.show_success("Concluído", f"Áudio salvo em:\n{output_file}")
            
        except Exception as e:
            logger.exception("Erro no pipeline de conversão.")
            self.view.show_error("Erro no Processamento", str(e))
        finally:
            self.view.reset_ui()

    def cancel_process(self):
        self.tts_service.cancel()
        self.view.update_status("Cancelando...")