import tkinter as tk

# ===== Configuración =====
TIMER_DURATION = 60 * 60  # 1 hora en segundos
remaining_seconds = TIMER_DURATION
timer_job = None  # id del after programado (para poder cancelarlo)
running = False

def format_time(seconds: int) -> str:
    hrs, rem = divmod(seconds, 3600)
    mins, secs = divmod(rem, 60)
    if hrs > 0:
        return f"{hrs:02}:{mins:02}:{secs:02}"
    return f"{mins:02}:{secs:02}"

def update_label():
    time_label.config(text=format_time(remaining_seconds))

def tick():
    """Descuenta 1 segundo y reprograma el siguiente tick si corresponde."""
    global remaining_seconds, timer_job, running
    if not running:
        return
    if remaining_seconds > 0:
        remaining_seconds -= 1
        update_label()
        timer_job = root.after(1000, tick)
    else:
        running = False
        status_label.config(text="🎁 ¡Recompensa lista!")
        start_button.config(state="normal")

def start_timer():
    """Inicia el conteo si está detenido."""
    global running, timer_job
    if running:
        return
    running = True
    status_label.config(text="Contando…")
    start_button.config(state="disabled")
    tick()

def reset_timer():
    """Reinicia a 1 hora y comienza a contar de nuevo (tu caso al completar misión)."""
    global remaining_seconds, running, timer_job
    if timer_job:
        root.after_cancel(timer_job)
    remaining_seconds = TIMER_DURATION
    running = False
    update_label()
    status_label.config(text="Listo para iniciar")
    start_button.config(state="normal")

def on_close():
    """Cierre seguro de la app."""
    if timer_job:
        try:
            root.after_cancel(timer_job)
        except Exception:
            pass
    root.destroy()

# ===== Interfaz =====
root = tk.Tk()
root.title("Once Human Timer ⏱️  (v0.1)")
root.geometry("360x240")
root.resizable(False, False)

title_label = tk.Label(root, text="Temporizador de 1 hora", font=("Segoe UI", 14, "bold"))
title_label.pack(pady=(16, 6))

time_label = tk.Label(root, text=format_time(remaining_seconds), font=("Consolas", 40))
time_label.pack(pady=6)

status_label = tk.Label(root, text="Listo para iniciar", font=("Segoe UI", 10))
status_label.pack(pady=(0, 12))

buttons = tk.Frame(root)
buttons.pack(pady=4)

start_button = tk.Button(buttons, text="▶ Iniciar", font=("Segoe UI", 11), width=12, command=start_timer)
start_button.grid(row=0, column=0, padx=6)

reset_button = tk.Button(buttons, text="🔄 Reiniciar (completé misión)", font=("Segoe UI", 11), width=22, command=reset_timer)
reset_button.grid(row=0, column=1, padx=6)

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()
