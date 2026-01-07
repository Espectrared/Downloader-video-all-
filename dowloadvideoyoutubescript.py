import customtkinter as ctk
import yt_dlp
import threading

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Universal Downloader")
        self.geometry("500x300")
        ctk.set_appearance_mode("dark")

        # UI Elements
        self.label = ctk.CTkLabel(self, text="Pega el link de TikTok, YT o IG", font=("Arial", 16))
        self.label.pack(pady=20)

        self.entry = ctk.CTkEntry(self, placeholder_text="https://...", width=400)
        self.entry.pack(pady=10)

        self.option_mode = ctk.CTkSegmentedButton(self, values=["Video", "Audio (MP3)"])
        self.option_mode.set("Video")
        self.option_mode.pack(pady=10)

        self.btn_descargar = ctk.CTkButton(self, text="Descargar ahora", command=self.iniciar_hilo)
        self.btn_descargar.pack(pady=20)

        self.status_label = ctk.CTkLabel(self, text="", text_color="yellow")
        self.status_label.pack(pady=5)

    def iniciar_hilo(self):
        # Usamos hilos para que la app no se bloquee durante la descarga
        thread = threading.Thread(target=self.descargar)
        thread.start()

    def descargar(self):
        url = self.entry.get()
        modo = self.option_mode.get()
        
        if not url:
            self.status_label.configure(text="¡Error: Pega un link!", text_color="red")
            return

        self.btn_descargar.configure(state="disabled")
        self.status_label.configure(text="Descargando...", text_color="yellow")

        opciones = {
            'outtmpl': '%(title)s.%(ext)s',
            'quiet': True,
            'no_warnings': True,
        }

        if modo == "Audio (MP3)":
            opciones.update({
                'format': 'bestaudio/best',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            })
        else:
            opciones['format'] = 'bestvideo+bestaudio/best'

        try:
            with yt_dlp.YoutubeDL(opciones) as ydl:
                ydl.download([url])
            self.status_label.configure(text="✅ ¡Descarga exitosa!", text_color="green")
        except Exception as e:
            self.status_label.configure(text=f"❌ Error: {str(e)[:40]}...", text_color="red")
        
        self.btn_descargar.configure(state="normal")

if __name__ == "__main__":
    app = App()
    app.mainloop()  