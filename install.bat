@echo off
echo Instalando dependencias do AudioDocs Pro...
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Para manipular audio, instale o FFMPEG:
echo Baixe em: https://github.com/BtbN/FFmpeg-Builds/releases
echo E adicione a pasta 'bin' nas Variaveis de Ambiente do Windows.
echo.
echo Instalação concluída! Execute o sistema com: python project/main.py
pause