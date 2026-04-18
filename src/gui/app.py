
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import asyncio
import os
import threading

# Import configurations and logic from other modules
from src import config
from src.utils.system import set_app_user_model_id
from src.logic.engine import run_dubbing_process

class AppDoblaje:
    def __init__(self, root):
        self.root = root
        
        # Set App ID for Windows Taskbar Icon
        set_app_user_model_id(config.APP_ID)
            
        self.root.title(config.APP_TITLE)
        
        # Window Dimensions and Centering
        w = config.WINDOW_WIDTH
        h = config.WINDOW_HEIGHT
        ws = root.winfo_screenwidth()
        hs = root.winfo_screenheight()
        x = (ws/2) - (w/2)
        y = (hs/2) - (h/2)
        self.root.geometry('%dx%d+%d+%d' % (w, h, x, y))
        
        # Application Icon
        try:
            # Construct path to icon relative to this file or cwd?
            # Since moved to src/ui/app.py, we need to go up two levels then into assets/images
            script_dir = os.path.dirname(os.path.abspath(__file__))
            # script_dir is src/ui
            # We want src/../assets/logo/logo-ico.ico -> c:/.../Doblar/assets/logo/logo-ico.ico
            base_dir = os.path.dirname(os.path.dirname(script_dir)) # Up to Doblar root
            icon_path = os.path.join(base_dir, "assets", "logo", "logo-ico.ico")
            
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
            else:
                 # Fallback: check relative to CWD if running from root
                 cwd_icon = os.path.join(os.getcwd(), "assets", "logo", "logo-ico.ico")
                 if os.path.exists(cwd_icon):
                     self.root.iconbitmap(cwd_icon)
        except Exception:
            pass
        
        # Set main window background
        self.root.configure(bg=config.BG_COLOR)
        
        # App State
        self.video_path = ""
        self.srt_path = ""
        
        # Setup UI Components
        self._setup_ui()

    def _setup_ui(self):
        """Initializes all UI widgets and styles."""
        
        # Main Container
        main_frame = tk.Frame(self.root, bg=config.BG_COLOR, padx=20)
        main_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 10))

        # Title Label
        lbl_title = tk.Label(
            main_frame, 
            text="DubVoice", 
            font=("Arial", 24, "bold"), 
            bg=config.BG_COLOR, 
            fg=config.ACCENT_COLOR
        )
        lbl_title.pack(pady=(0, 20))

        # 1. Video Selection Section
        self.btn_video = tk.Button(
            main_frame, 
            text="1. Seleccionar Video (MP4)", 
            command=self.seleccionar_video, 
            bg=config.BTN_BG, 
            fg=config.BTN_FG, 
            font=("Arial", 10, "bold"), 
            bd=0, 
            activebackground=config.BTN_FG, 
            activeforeground=config.BG_COLOR, 
            padx=10, pady=5,
            cursor="hand2"
        )
        self.btn_video.pack(fill=tk.X, pady=5)
        
        self.lbl_video = tk.Label(
            main_frame, 
            text="Ningún archivo seleccionado", 
            bg=config.BG_COLOR, 
            fg="#888888", 
            font=("Arial", 9)
        )
        self.lbl_video.pack(pady=(0, 10))

        # 2. Subtitle Selection Section
        self.btn_srt = tk.Button(
            main_frame, 
            text="2. Seleccionar Subtítulos (SRT)", 
            command=self.seleccionar_srt, 
            bg=config.BTN_BG, 
            fg=config.BTN_FG, 
            font=("Arial", 10, "bold"), 
            bd=0, 
            activebackground=config.BTN_FG, 
            activeforeground=config.BG_COLOR, 
            padx=10, pady=5,
            cursor="hand2"
        )
        self.btn_srt.pack(fill=tk.X, pady=5)
        
        self.lbl_srt = tk.Label(
            main_frame, 
            text="Ningún archivo seleccionado", 
            bg=config.BG_COLOR, 
            fg="#888888", 
            font=("Arial", 9)
        )
        self.lbl_srt.pack(pady=(0, 10))

        # 3. Voice Selection Section
        tk.Label(
            main_frame, 
            text="3. Seleccionar Voz:", 
            bg=config.BG_COLOR, 
            fg=config.FG_COLOR, 
            font=("Arial", 10)
        ).pack(pady=5)
        
        # Combobox Styling
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "TCombobox", 
            fieldbackground=config.BTN_BG, 
            background=config.BTN_BG, 
            foreground=config.FG_COLOR, 
            arrowcolor=config.FG_COLOR
        )
        
        self.combo_voz = ttk.Combobox(
            main_frame, 
            values=list(config.AVAILABLE_VOICES.keys()), 
            state="readonly", 
            font=("Arial", 10)
        )
        self.combo_voz.current(0)
        self.combo_voz.pack(fill=tk.X, pady=5)

        # Action Button
        self.btn_run = tk.Button(
            main_frame, 
            text="GENERAR DOBLAJE", 
            command=self.ejecutar_proceso, 
            bg=config.ACCENT_COLOR, 
            fg="#000000", 
            font=("Arial", 12, "bold"), 
            bd=0, 
            activebackground="#00b359", 
            activeforeground="white", 
            padx=10, pady=10,
            cursor="hand2"
        )
        self.btn_run.pack(fill=tk.X, pady=(30, 0))

    def seleccionar_video(self):
        filename = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4")])
        if filename:
            self.video_path = filename
            self.lbl_video.config(text=os.path.basename(self.video_path), fg=config.FG_COLOR)

    def seleccionar_srt(self):
        filename = filedialog.askopenfilename(filetypes=[("Subtitle files", "*.srt")])
        if filename:
            self.srt_path = filename
            self.lbl_srt.config(text=os.path.basename(self.srt_path), fg=config.FG_COLOR)

    def ejecutar_proceso(self):
        if not self.video_path or not self.srt_path:
            messagebox.showwarning("Error", "Selecciona ambos archivos")
            return
        
        # Disable button to prevent double clicks
        self.btn_run.config(state=tk.DISABLED, text="PROCESANDO...")
        
        # Run async process in the event loop, blocking the UI as per original design
        # Ideally this should be threaded, but we respect "Keep behavior unchanged" 
        # except where structure is concerned. If the original blocked, we block.
        # But wait, asyncio.run() blocks. To update UI (like disabling button), 
        # we need to ensure the UI updates happen before the block.
        self.root.update()
        
        try:
            voice_key = self.combo_voz.get()
            asyncio.run(run_dubbing_process(self.video_path, self.srt_path, voice_key))
            messagebox.showinfo("Éxito", "Video guardado como: video_doblado_es.mp4")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un problema: {str(e)}")
        finally:
            self.btn_run.config(state=tk.NORMAL, text="GENERAR DOBLAJE")

