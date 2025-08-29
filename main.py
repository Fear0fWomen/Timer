import tkinter as tk
import pygame

class EventTimer:
    def __init__(self, parent_frame, duration, event_name):
        self.parent_frame = parent_frame
        self.duration = duration
        self.event_name = event_name

        self.remaining_seconds = self.duration
        self.running = False
        self.timer_job = None
        
        # Pre-cargar el sonido para reproducción en el constructor
        try:
            self.sound = pygame.mixer.Sound("alerta.mp3")
        except pygame.error as e:
            print(f"No se pudo cargar el sonido: {e}")
            self.sound = None # Asigna None si hay un error
        
        # Widgets principales
        self.time_label = tk.Label(self.parent_frame, text=self.format_time(), font=("Consolas", 24))
        self.time_label.pack(pady=5)
        
        self.start_button = tk.Button(self.parent_frame, text=f"Iniciar {self.event_name}", command=self.start_timer)
        self.start_button.pack(pady=5)
        
        self.reset_button = tk.Button(self.parent_frame, text="Reiniciar", command=self.reset_timer)
        self.reset_button.pack(pady=5)

        # --- Control de volumen ---
        self.volume_label = tk.Label(self.parent_frame, text="Volumen", font=("Segoe UI", 10))
        self.volume_label.pack(pady=(10, 0))

        volume_frame = tk.Frame(self.parent_frame)
        volume_frame.pack()

        self.minus_button = tk.Button(volume_frame, text="-", command=self.decrease_volume)
        self.minus_button.pack(side="left")

        self.volume_scale = tk.Scale(volume_frame, from_=0, to=100, orient="horizontal", command=self.set_volume)
        self.volume_scale.set(50)  # Establecer el volumen inicial a la mitad
        self.volume_scale.pack(side="left")

        self.plus_button = tk.Button(volume_frame, text="+", command=self.increase_volume)
        self.plus_button.pack(side="left")

    def format_time(self) -> str:
        hrs, rem = divmod(self.remaining_seconds, 3600)
        mins, secs = divmod(rem, 60)
        if hrs > 0:
            return f"{hrs:02}:{mins:02}:{secs:02}"
        return f"{mins:02}:{secs:02}"
    
    def update_label(self):
        self.time_label.config(text=self.format_time())
    
    def tick(self):
        if not self.running:
            return
        if self.remaining_seconds > 0:
            self.remaining_seconds -= 1
            self.update_label()
            self.timer_job = self.parent_frame.after(1000, self.tick)
        else:
            self.running = False
            self.start_button.config(state="normal")
            
            # Reproducir el sonido
            if self.sound:
                self.sound.play()
    
    def start_timer(self):
        if self.running:
            return
        self.running = True
        self.start_button.config(state="disabled")
        self.tick()

    def reset_timer(self):
        if self.timer_job:
            self.parent_frame.after_cancel(self.timer_job)
        self.remaining_seconds = self.duration
        self.running = False
        self.update_label()
        self.start_button.config(state="normal")

    # --- Métodos de control de volumen ---
    def set_volume(self, value):
        # Establece el volumen del sonido de alerta
        vol = int(value) / 100.0
        if self.sound:
            self.sound.set_volume(vol)

    def increase_volume(self):
        current_vol = self.volume_scale.get()
        if current_vol < 100:
            self.volume_scale.set(current_vol + 1)

    def decrease_volume(self):
        current_vol = self.volume_scale.get()
        if current_vol > 0:
            self.volume_scale.set(current_vol - 1)

# ===== Interfaz Principal =====
root = tk.Tk()
root.title("Timer ⏱️")
root.geometry("480x780")
root.resizable(False, False)
pygame.mixer.init()

main_frame = tk.Frame(root, padx=10, pady=10)
main_frame.pack(expand=True, fill="both")

timer_evento_1 = EventTimer(main_frame, 3600, "Operacion Quiron")
timer_evento_2 = EventTimer(main_frame, 3600, "Paraiso Perdido")
timer_evento_3 = EventTimer(main_frame, 2, "Prueba de volumen")

def on_close():
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()