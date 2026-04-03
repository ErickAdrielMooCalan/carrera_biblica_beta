import tkinter as tk
from tkinter import ttk
import threading
import time
import pygame
import os
import sys

# ---------- CONFIG ----------
TIMER_SECONDS = 60
TEAM_DISPLAY_TIME = 7
question_window_ref = None

teams = [
    ("Emanuel", "green"),
    ("Centinelas", "blue"),
    ("Gedeón", "red"),
    ("Peniel", "orange")
]

current_team_index = 0
paused = False
remaining_time = TIMER_SECONDS
fullscreen = False

# ---------- TEXTOS POR CASILLA ----------
questions = {
    1: {"intro": "¿En qué templo específico colocaron los filisteos la cabeza de Saúl?",
        "question": "¿En qué templo específico colocaron los filisteos la cabeza de Saúl?"},

    2: {"intro": "¿Cuál fue la razón principal que dio David a la asamblea para traer de regreso el arca de Dios?",
        "question": "¿Cuál fue la razón principal que dio David a la asamblea para traer de regreso el arca de Dios?"},

    3: {"intro": "¿Cómo se llamaba el hijo primogénito de Benjamín?",
        "question": "¿Cómo se llamaba el hijo primogénito de Benjamín?"},

    4: {"intro": "¿A qué animal mató Benaía hijo de Joiada dentro de un foso en un día de nieve?",
        "question": "¿A qué animal mató Benaía hijo de Joiada dentro de un foso en un día de nieve?"},

    5: {"intro": "¿En qué momento específico se debían poner por orden los panes de la proposición?",
        "question": "¿En qué momento específico se debían poner por orden los panes de la proposición?"},

    6: {"intro": "Menciona al menos 3 instrumentos musicales con los cuales se regocijaban David y todo Israel delante de Dios mientras transportaban el arca.",
        "question": "Menciona al menos 3 instrumentos musicales con los cuales se regocijaban David y todo Israel delante de Dios mientras transportaban el arca."},

    7: {"intro": "¿Quién fue el personaje que edificó las ciudades de Ono y Lod con sus aldeas?",
        "question": "¿Quién fue el personaje que edificó las ciudades de Ono y Lod con sus aldeas?"},

    8: {"intro": "¿En casa de quién quedó el arca después del incidente?",
        "question": "¿En casa de quién quedó el arca después del incidente?"},

    9: {"intro": "¿De qué manera vinieron los hombres de guerra a Hebrón para poner a David por rey?",
        "question": "¿De qué manera vinieron los hombres de guerra a Hebrón para poner a David por rey?"},

    10: {"intro": "¿En qué lugar específico cayeron heridos los israelitas cuando huían de los filisteos?",
         "question": "¿En qué lugar específico cayeron heridos los israelitas cuando huían de los filisteos?"},

    11: {"intro": "¿Qué habilidades especiales tenían los hijos de Ulam?",
         "question": "¿Qué habilidades especiales tenían los hijos de Ulam?"},

    12: {"intro": "¿Desde qué lugar hasta qué lugar derrotó el ejército de David a los filisteos siguiendo las instrucciones de Dios?",
         "question": "¿Desde qué lugar hasta qué lugar derrotó el ejército de David a los filisteos siguiendo las instrucciones de Dios?"},

    13: {"intro": "¿Cuál fue la razón por la cual los habitantes de Judá fueron transportados a Babilonia?",
         "question": "¿Cuál fue la razón por la cual los habitantes de Judá fueron transportados a Babilonia?"},

    14: {"intro": "¿Cuántos hombres de la tribu de Benjamín se unieron a David?",
         "question": "¿Cuántos hombres de la tribu de Benjamín se unieron a David?"},

    15: {"intro": "¿Qué hizo David con el agua del pozo de Belén que los tres valientes le trajeron arriesgando sus vidas?",
         "question": "¿Qué hizo David con el agua del pozo de Belén que los tres valientes le trajeron arriesgando sus vidas?"},

    16: {"intro": "¿De qué cosas específicas estaba a cargo Matatías?",
         "question": "¿De qué cosas específicas estaba a cargo Matatías?"},

    17: {"intro": "Menciona al menos 2 cosas que hicieron los hombres valientes con los cuerpos de Saúl y de sus hijos.",
         "question": "Menciona al menos 2 cosas que hicieron los hombres valientes con los cuerpos de Saúl y de sus hijos."},

    18: {"intro": "¿En qué lugar específico se extendieron los filisteos cuando subieron en busca de David?",
         "question": "¿En qué lugar específico se extendieron los filisteos cuando subieron en busca de David?"},

    19: {"intro": "¿Quién fue el encargado de reparar el resto de la ciudad de Jerusalén después de que David edificó alrededor de Milo?",
         "question": "¿Quién fue el encargado de reparar el resto de la ciudad de Jerusalén después de que David edificó alrededor de Milo?"},

    20: {"intro": "¿Cuántos hombres de la tribu de Efraín se unieron a David?",
         "question": "¿Cuántos hombres de la tribu de Efraín se unieron a David?"},
}
# ---------- RUTA RECURSOS ----------
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


# ---------- AUDIO ----------
pygame.mixer.init()

def play_audio():
    music_path = resource_path("music/timer.mp3")
    pygame.mixer.music.load(music_path)
    pygame.mixer.music.play()

def pause_audio():
    pygame.mixer.music.pause()

def resume_audio():
    pygame.mixer.music.unpause()

def stop_audio():
    pygame.mixer.music.stop()

# ---------- FULLSCREEN FALSO ----------
def set_fake_fullscreen(window, x, y, w, h):
    window.overrideredirect(True)
    window.geometry(f"{w}x{h}+{x}+{y}")

def unset_fake_fullscreen(window, x, y, w, h):
    window.overrideredirect(False)
    window.geometry(f"{w}x{h}+{x}+{y}")

# ---------- VENTANA DE PREGUNTA ----------
def open_question(button_number):
    global current_team_index, paused, remaining_time, question_window_ref

    paused = False
    remaining_time = TIMER_SECONDS

    team_name, team_color = teams[current_team_index]
    current_team_index = (current_team_index + 1) % len(teams)

    data = questions[button_number]

    question_window = tk.Toplevel(root)
    question_window_ref = question_window
    question_window.configure(bg="white")
    #question_window.iconbitmap(resource_path("images/icon_logo.ico"))
    question_window.iconphoto(False, icon_img)
    question_window.protocol("WM_DELETE_WINDOW", lambda: None)

    root.update_idletasks()
    x, y = root.winfo_x(), root.winfo_y()
    w, h = root.winfo_width(), root.winfo_height()
    if fullscreen:
        set_fake_fullscreen(question_window, x, y, w, h)
    else:
        question_window.geometry(f"{w}x{h}+{x}+{y}")

    question_window.transient(root)
    question_window.grab_set()

    frame = tk.Frame(question_window, bg="white")
    frame.place(relx=0.5, rely=0.5, anchor="center")

    team_label = tk.Label(frame, text=team_name, fg=team_color,
                          font=("Arial", 50, "bold"), bg="white")
    team_label.pack(pady=10)

    intro_text = tk.Label(frame, text=data["intro"],
                          font=("Arial", 45), bg="white",
                          wraplength=1100, justify="center")
    intro_text.pack(pady=20)

    question_label = tk.Label(frame, text=data["question"],
                              font=("Arial", 45), bg="white",
                              wraplength=1100, justify="center")

    progress = ttk.Progressbar(
        frame,
        length=1200,
        maximum=TIMER_SECONDS,
        style="green.Horizontal.TProgressbar"
    )
    progress["value"] = TIMER_SECONDS

    control_frame = tk.Frame(frame, bg="white")

    pause_btn = tk.Button(control_frame, text="Pausar",
                          font=("Arial", 18), width=12)

    close_btn = tk.Button(control_frame, text="Cerrar",
                          font=("Arial", 18),
                          command=lambda: close_question(question_window))

    pause_btn.grid(row=0, column=0, padx=20)
    close_btn.grid(row=0, column=1, padx=20)

    end_label = tk.Label(frame, text="Se ha acabado el tiempo",
                         font=("Arial", 34, "bold"),
                         fg="red", bg="white")

    def toggle_pause():
        global paused
        paused = not paused
        pause_btn.config(text="Reanudar" if paused else "Pausar")
        pause_audio() if paused else resume_audio()

    pause_btn.config(command=toggle_pause)

    def start_timer():
        global remaining_time
        if remaining_time == TIMER_SECONDS:
            play_audio()
        if remaining_time < 0:
            stop_audio()
            end_label.pack(pady=20)
            return
        if not paused:
            progress["value"] = remaining_time
            progress.configure(
                style="red.Horizontal.TProgressbar" if remaining_time <= 30 else "green.Horizontal.TProgressbar"
            )
            remaining_time -= 1
        question_window.after(1000, start_timer)

    def show_question():
        team_label.pack_forget()
        intro_text.pack_forget()
        question_label.pack(pady=20)
        progress.pack(pady=15)
        control_frame.pack(pady=20)
        start_timer()

    question_window.after(TEAM_DISPLAY_TIME * 1000, show_question)

# ---------- CERRAR ----------
def close_question(window):
    global question_window_ref
    stop_audio()
    window.destroy()
    question_window_ref = None

# ---------- FULLSCREEN ----------
def toggle_fullscreen():
    global fullscreen, question_window_ref

    root.update_idletasks()
    x, y = root.winfo_x(), root.winfo_y()
    w, h = root.winfo_width(), root.winfo_height()

    if not fullscreen:
        set_fake_fullscreen(root, x, y, w, h)
        fullscreen_btn.config(text="Modo ventana")
        fullscreen = True
        if question_window_ref:
            set_fake_fullscreen(question_window_ref, x, y, w, h)
    else:
        unset_fake_fullscreen(root, x, y, w, h)
        root.state("zoomed")
        fullscreen_btn.config(text="Pantalla completa")
        fullscreen = False
        if question_window_ref:
            unset_fake_fullscreen(question_window_ref, x, y, w, h)

# ---------- REINICIAR ----------
def reset_game():
    global current_team_index
    current_team_index = 0
    for btn in buttons.values():
        btn.grid()

# ---------- SALIR ----------
def exit_program():
    root.destroy()

# ---------- VENTANA PRINCIPAL ----------
root = tk.Tk()
root.title("Carrera Bíblica")
#root.iconbitmap(resource_path("images/icon_logo.ico"))
icon_img = tk.PhotoImage(file=resource_path("images/icon_logo.png"))
root.iconphoto(False, icon_img)
root.state("zoomed")

# ---------- ESTILOS ----------
style = ttk.Style()
style.theme_use("default")
style.configure("green.Horizontal.TProgressbar", troughcolor="white", background="green")
style.configure("red.Horizontal.TProgressbar", troughcolor="white", background="red")

# ---------- BARRA SUPERIOR ----------
top_bar = tk.Frame(root)
top_bar.pack(fill="x", pady=10)
tk.Button(top_bar, text="Salir", font=("Arial", 14), command=exit_program).pack(side="left", padx=10)
tk.Button(top_bar, text="Reiniciar", font=("Arial", 14), command=reset_game).pack(side="left", padx=10)
fullscreen_btn = tk.Button(top_bar, text="Pantalla completa", font=("Arial", 14), command=toggle_fullscreen)
fullscreen_btn.pack(side="left", padx=10)

# ---------- TÍTULO ----------
tk.Label(root, text="Carrera Bíblica 4 de Abril de 2026",
         font=("Arial", 36, "bold")).pack(pady=20)

# ---------- CUADRÍCULA ----------
grid_frame = tk.Frame(root)
grid_frame.pack(expand=True, fill="both")

buttons = {}
rows, cols = 4, 5
num = 1
for i in range(rows):
    grid_frame.rowconfigure(i, weight=1)
for j in range(cols):
    grid_frame.columnconfigure(j, weight=1)
for i in range(rows):
    for j in range(cols):
        btn = tk.Button(grid_frame, text=str(num),
                        font=("Arial", 38, "bold"),
                        command=lambda n=num: select_cell(n))
        btn.grid(row=i, column=j, sticky="nsew", padx=20, pady=20)
        buttons[num] = btn
        num += 1

def select_cell(num):
    buttons[num].grid_remove()
    open_question(num)

root.mainloop()
