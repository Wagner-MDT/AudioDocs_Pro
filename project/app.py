from project.gui.main_window import MainWindow
from project.utils.logger import logger

class App:
    """Bootstrapper da Aplicação."""
    
    def __init__(self):
        logger.info("Inicializando AudioDocs Pro...")
        self.main_window = MainWindow()

    def run(self):
        try:
            self.main_window.mainloop()
        except Exception as e:
            logger.critical(f"Erro fatal na aplicação: {e}")