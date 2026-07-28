import sys
import os

# Garante que o diretório raiz está no path para os imports absolutos funcionarem
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from project.app import App

if __name__ == "__main__":
    app = App()
    app.run()