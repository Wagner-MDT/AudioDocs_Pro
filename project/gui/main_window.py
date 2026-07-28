import customtkinter as ctk
from tkinter import filedialog, messagebox
from project.controllers.main_controller import MainController

# Configuração Global de Tema
ctk.set_appearance_mode("Dark")  
ctk.set_default_color_theme("blue") 

class MainWindow(ctk.CTk):
    """Interface principal do aplicativo usando CustomTkinter."""
    
    def __init__(self):
        super().__init__()
        
        self.title("AudioDocs Pro - Conversor AI")
        self.geometry("900x600")
        self.minsize(800, 500)
        
        self.controller = MainController(self)
        self.selected_file = None
        
        self._build_ui()

    def _build_ui(self):
        # Grid Layout Principal
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ================= SIDEBAR =================
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.grid_rowconfigure(5, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar, text="AudioDocs Pro", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.btn_select = ctk.CTkButton(self.sidebar, text="Selecionar Arquivo", command=self.select_file)
        self.btn_select.grid(row=1, column=0, padx=20, pady=10)

        # Controles de Voz
        self.label_voice = ctk.CTkLabel(self.sidebar, text="Voz da IA:")
        self.label_voice.grid(row=2, column=0, padx=20, pady=(20, 0), sticky="w")
        self.combo_voice = ctk.CTkComboBox(self.sidebar, values=list(self.controller.voices.keys()))
        self.combo_voice.grid(row=3, column=0, padx=20, pady=5)
        self.combo_voice.set(self.controller.config.get("last_voice"))

        self.label_speed = ctk.CTkLabel(self.sidebar, text="Velocidade:")
        self.label_speed.grid(row=4, column=0, padx=20, pady=(10, 0), sticky="w")
        self.combo_speed = ctk.CTkComboBox(self.sidebar, values=["-50%", "-25%", "+0%", "+25%", "+50%"])
        self.combo_speed.grid(row=5, column=0, padx=20, pady=5, sticky="n")
        self.combo_speed.set("+0%")

        # ================= ÁREA PRINCIPAL =================
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        
        self.file_label = ctk.CTkLabel(self.main_frame, text="Nenhum arquivo selecionado.", font=ctk.CTkFont(size=16))
        self.file_label.grid(row=0, column=0, padx=20, pady=40)

        # Progresso
        self.status_label = ctk.CTkLabel(self.main_frame, text="Aguardando...")
        self.status_label.grid(row=1, column=0, padx=20, pady=(40, 10))
        
        self.progressbar = ctk.CTkProgressBar(self.main_frame, mode="determinate")
        self.progressbar.grid(row=2, column=0, padx=40, pady=10, sticky="ew")
        self.progressbar.set(0)

        # Botões de Ação
        self.action_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.action_frame.grid(row=3, column=0, pady=40)

        self.btn_convert = ctk.CTkButton(self.action_frame, text="Converter para Áudio", command=self.start_conversion, height=40, font=ctk.CTkFont(weight="bold"))
        self.btn_convert.grid(row=0, column=0, padx=10)

        self.btn_cancel = ctk.CTkButton(self.action_frame, text="Cancelar", command=self.cancel_conversion, fg_color="#C0392B", hover_color="#922B21", height=40)
        self.btn_cancel.grid(row=0, column=1, padx=10)
        self.btn_cancel.configure(state="disabled")

    def select_file(self):
        filetypes = (
            ('Documentos Suportados', '*.pdf *.docx *.txt'),
            ('PDF', '*.pdf'),
            ('Word', '*.docx'),
            ('Texto', '*.txt')
        )
        filename = filedialog.askopenfilename(title='Selecione um documento', filetypes=filetypes)
        
        if filename:
            self.selected_file = filename
            self.file_label.configure(text=f"Arquivo:\n{filename}")
            
    def start_conversion(self):
        if not self.selected_file:
            messagebox.showwarning("Aviso", "Selecione um arquivo primeiro!")
            return
            
        self.btn_convert.configure(state="disabled")
        self.btn_cancel.configure(state="normal")
        self.btn_select.configure(state="disabled")
        
        voice = self.combo_voice.get()
        speed = self.combo_speed.get()
        
        # Envia para o controller processar em background
        self.controller.process_file(self.selected_file, voice, speed)

    def cancel_conversion(self):
        self.controller.cancel_process()
        self.reset_ui()

    def update_status(self, text: str):
        self.status_label.configure(text=text)

    def set_progress(self, value: float):
        self.progressbar.set(value)
        
    def reset_ui(self):
        self.btn_convert.configure(state="normal")
        self.btn_select.configure(state="normal")
        self.btn_cancel.configure(state="disabled")
        self.progressbar.set(0)

    def show_error(self, title: str, message: str):
        messagebox.showerror(title, message)
        
    def show_success(self, title: str, message: str):
        messagebox.showinfo(title, message)