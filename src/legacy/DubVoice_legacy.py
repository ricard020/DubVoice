import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import asyncio
import edge_tts
from pysubs2 import SSAFile
from pydub import AudioSegment
from moviepy import VideoFileClip, AudioFileClip
import os
import ctypes

class AppDoblaje:
    def __init__(self, root):
        self.root = root
        # Configurar ID de la App para que el icono se muestre en la barra de tareas
        myappid = 'dubvoice.app.gui.1.0' 
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
        except Exception:
            pass
            
        self.root.title("DubVoice - Plataforma de doblaje con IA para traducir videos")
        
        # Dimensiones de la ventana
        w = 650 # Un poco más ancho para el título largo
        h = 400
        
        # Centrar ventana en pantalla
        ws = root.winfo_screenwidth()
        hs = root.winfo_screenheight()
        x = (ws/2) - (w/2)
        y = (hs/2) - (h/2)
        self.root.geometry('%dx%d+%d+%d' % (w, h, x, y))
        
        # Icono de la aplicación
        try:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            icon_path = os.path.join(script_dir, "logo", "logo-ico.ico")
            if os.path.exists(icon_path):
                self.root.iconbitmap(icon_path)
        except Exception:
            pass
        
        # Paleta de colores de Alto Contraste
        self.bg_color = "#121212"      # Fondo muy oscuro
        self.fg_color = "#FFFFFF"      # Texto blanco brillante
        self.accent_color = "#00E676"  # Verde neón para acciones principales
        self.btn_bg = "#2C2C2C"        # Fondo de botones secundarios
        self.btn_fg = "#03DAC6"        # Texto cian para botones secundarios
        
        self.root.configure(bg=self.bg_color)
        
        self.video_path = ""
        self.srt_path = ""
        self.voces = {
            "México (Dalia)": "es-MX-DaliaNeural",
            "México (Jorge)": "es-MX-JorgeNeural",
            "España (Álvaro)": "es-ES-AlvaroNeural",
            "España (Elvira)": "es-ES-ElviraNeural",
            "EE.UU (Alonso)": "es-US-AlonsoNeural"
        }

        # Estilo para frames
        main_frame = tk.Frame(root, bg=self.bg_color, padx=20)
        main_frame.pack(fill=tk.BOTH, expand=True, pady=(20, 10))



        # Título
        lbl_title = tk.Label(main_frame, text="DubVoice", font=("Arial", 24, "bold"), bg=self.bg_color, fg=self.accent_color)
        lbl_title.pack(pady=(0, 20))

        # Sección Video
        self.btn_video = tk.Button(main_frame, text="1. Seleccionar Video (MP4)", command=self.seleccionar_video, 
                                   bg=self.btn_bg, fg=self.btn_fg, font=("Arial", 10, "bold"), bd=0, activebackground=self.btn_fg, activeforeground=self.bg_color, padx=10, pady=5)
        self.btn_video.pack(fill=tk.X, pady=5)
        
        self.lbl_video = tk.Label(main_frame, text="Ningún archivo seleccionado", bg=self.bg_color, fg="#888888", font=("Arial", 9))
        self.lbl_video.pack(pady=(0, 10))

        # Sección Subtítulos
        self.btn_srt = tk.Button(main_frame, text="2. Seleccionar Subtítulos (SRT)", command=self.seleccionar_srt, 
                                 bg=self.btn_bg, fg=self.btn_fg, font=("Arial", 10, "bold"), bd=0, activebackground=self.btn_fg, activeforeground=self.bg_color, padx=10, pady=5)
        self.btn_srt.pack(fill=tk.X, pady=5)
        
        self.lbl_srt = tk.Label(main_frame, text="Ningún archivo seleccionado", bg=self.bg_color, fg="#888888", font=("Arial", 9))
        self.lbl_srt.pack(pady=(0, 10))

        # Sección Voz
        tk.Label(main_frame, text="3. Seleccionar Voz:", bg=self.bg_color, fg=self.fg_color, font=("Arial", 10)).pack(pady=5)
        
        # Estilo personalizado para Combobox (limitado en tk estándar, pero funcional)
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TCombobox", fieldbackground=self.btn_bg, background=self.btn_bg, foreground=self.fg_color, arrowcolor=self.fg_color)
        
        self.combo_voz = ttk.Combobox(main_frame, values=list(self.voces.keys()), state="readonly", font=("Arial", 10))
        self.combo_voz.current(0)
        self.combo_voz.pack(fill=tk.X, pady=5)

        # Botón Acción
        self.btn_run = tk.Button(main_frame, text="GENERAR DOBLAJE", command=self.ejecutar_proceso, 
                                 bg=self.accent_color, fg="#000000", font=("Arial", 12, "bold"), bd=0, activebackground="#00b359", activeforeground="white", padx=10, pady=10)
        self.btn_run.pack(fill=tk.X, pady=(30, 0))

    def seleccionar_video(self):
        self.video_path = filedialog.askopenfilename(filetypes=[("Video files", "*.mp4")])
        if self.video_path:
            self.lbl_video.config(text=os.path.basename(self.video_path), fg=self.fg_color)

    def seleccionar_srt(self):
        self.srt_path = filedialog.askopenfilename(filetypes=[("Subtitle files", "*.srt")])
        if self.srt_path:
            self.lbl_srt.config(text=os.path.basename(self.srt_path), fg=self.fg_color)

    async def proceso_ia(self):
        subs = SSAFile.load(self.srt_path)
        audio_final = AudioSegment.silent(duration=0)
        voz_seleccionada = self.voces[self.combo_voz.get()]
        
        for i, line in enumerate(subs):
            duracion_deseada = line.end - line.start
            temp_file = f"temp_{i}.mp3"
            
            communicate = edge_tts.Communicate(line.text, voz_seleccionada)
            await communicate.save(temp_file)
            
            audio_segmento = AudioSegment.from_mp3(temp_file)
            duracion_real = len(audio_segmento)
            
            if duracion_real > duracion_deseada:
                factor = duracion_real / duracion_deseada
                audio_segmento = audio_segmento.speedup(playback_speed=factor)
            
            silencio_necesario = line.start - len(audio_final)
            if silencio_necesario > 0:
                audio_final += AudioSegment.silent(duration=silencio_necesario)
            
            audio_final += audio_segmento
            os.remove(temp_file)

        audio_final.export("doblaje_temporal.mp3", format="mp3")
        
        video_clip = VideoFileClip(self.video_path)
        audio_clip = AudioFileClip("doblaje_temporal.mp3")
        
        video_final = video_clip.with_audio(audio_clip)
        video_final.write_videofile("video_doblado_es.mp4", codec="libx264", audio_codec="aac")
        
        audio_clip.close()
        video_clip.close()
        os.remove("doblaje_temporal.mp3")

    def ejecutar_proceso(self):
        if not self.video_path or not self.srt_path:
            messagebox.showwarning("Error", "Selecciona ambos archivos")
            return
        
        try:
            asyncio.run(self.proceso_ia())
            messagebox.showinfo("Éxito", "Video guardado como: video_doblado_es.mp4")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un problema: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AppDoblaje(root)
    root.mainloop()