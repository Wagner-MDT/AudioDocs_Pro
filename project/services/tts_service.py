import asyncio
import edge_tts
import os
from typing import Callable
from project.utils.logger import logger

class TTSService:
    """Serviço assíncrono para conversão de Texto para Voz usando Microsoft Edge TTS."""
    
    def __init__(self):
        self.is_paused = False
        self.is_cancelled = False
        
    async def _generate_audio_chunk(self, text_chunk: str, voice: str, rate: str, output_path: str):
        communicate = edge_tts.Communicate(text_chunk, voice, rate=rate)
        await communicate.save(output_path)
        
    def cancel(self):
        self.is_cancelled = True
        logger.info("Conversão cancelada pelo usuário.")

    async def convert_text_to_audio(
        self, 
        text: str, 
        output_file: str, 
        voice: str = "pt-BR-AntonioNeural", 
        rate: str = "+0%", 
        progress_callback: Callable[[float], None] = None
    ):
        logger.info(f"Iniciando conversão para {output_file} com a voz {voice}")
        self.is_cancelled = False
        
        # Divisão inteligente para textos grandes (chunks de ~2000 caracteres baseados em pontuação)
        chunks = [text[i:i+2000] for i in range(0, len(text), 2000)]
        total_chunks = len(chunks)
        
        temp_files = []
        
        try:
            for i, chunk in enumerate(chunks):
                if self.is_cancelled:
                    break
                    
                temp_file = f"temp_chunk_{i}.mp3"
                temp_files.append(temp_file)
                
                await self._generate_audio_chunk(chunk, voice, rate, temp_file)
                
                if progress_callback:
                    progress = (i + 1) / total_chunks
                    progress_callback(progress)
                    
            if not self.is_cancelled:
                self._merge_audios(temp_files, output_file)
                logger.info("Conversão concluída com sucesso.")
                
        except Exception as e:
            logger.error(f"Erro durante conversão TTS: {e}")
            raise e
        finally:
            self._cleanup_temp_files(temp_files)

    def _merge_audios(self, temp_files: list, output_file: str):
        """Usa pydub e ffmpeg para juntar os chunks de áudio."""
        try:
            from pydub import AudioSegment
            combined = AudioSegment.empty()
            for file in temp_files:
                if os.path.exists(file):
                    audio = AudioSegment.from_mp3(file)
                    combined += audio
            
            combined.export(output_file, format=output_file.split('.')[-1])
        except Exception as e:
            logger.error(f"Erro ao juntar áudios. FFMPEG está instalado? Erro: {e}")
            raise RuntimeError("Falha ao processar arquivo final. Verifique a instalação do FFMPEG.")

    def _cleanup_temp_files(self, files: list):
        for f in files:
            if os.path.exists(f):
                try:
                    os.remove(f)
                except Exception:
                    pass