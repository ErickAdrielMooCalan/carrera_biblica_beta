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
    ("Oreb", "green"),
    ("David", "blue"),
    ("Even-Ezer", "red"),
    ("Emmanuel", "orange"),
    ("Génesis", "purple")
]

current_team_index = 0
paused = False
remaining_time = TIMER_SECONDS
fullscreen = False

# ---------- TEXTOS POR CASILLA ----------
questions = {
    1: {"intro": "¿Qué le prometió Jonatán a David cuando David le dijo lo que deseaba?",
        "question": "¿Qué le prometió Jonatán a David cuando David le dijo lo que deseaba?"},

    2: {"intro": "¿Qué le preguntó el sacerdote Ahimelec a David cuando lo vio llegar solo?",
        "question": "¿Qué le preguntó el sacerdote Ahimelec a David cuando lo vio llegar solo?"},

    3: {"intro": "¿Qué estaban haciendo los hombres de David cuando Saúl entró en la cueva?",
        "question": "¿Qué estaban haciendo los hombres de David cuando Saúl entró en la cueva?"},

    4: {"intro": "¿Qué le dijeron a David que estaban haciendo los filisteos en Keila?",
        "question": "¿Qué le dijeron a David que estaban haciendo los filisteos en Keila?"},

    5: {"intro": "¿Cuántos hombres escogidos de todo Israel tomó Saúl para buscar a David?",
        "question": "¿Cuántos hombres escogidos de todo Israel tomó Saúl para buscar a David?"},

    6: {"intro": "¿Qué pidió David al sacerdote Ahimelec porque tenía hambre?",
        "question": "¿Qué pidió David al sacerdote Ahimelec porque tenía hambre?"},

    7: {"intro": "Uno de los hijos de Ahimelec huyó con David ¿Cómo se llamaba dicho personaje?",
        "question": "Uno de los hijos de Ahimelec huyó con David ¿Cómo se llamaba dicho personaje?"},

    8: {"intro": "¿Dónde debía esconderse David según el plan que acordaron con Jonatán?",
        "question": "¿Dónde debía esconderse David según el plan que acordaron con Jonatán?"},

    9: {"intro": "¿Qué hizo David para que pensaran que estaba loco delante de Aquis?",
        "question": "¿Qué hizo David para que pensaran que estaba loco delante de Aquis?"},

    10: {"intro": "¿Qué le prometió Jonatán a David si su padre planeaba hacerle mal?",
         "question": "¿Qué le prometió Jonatán a David si su padre planeaba hacerle mal?"},

    11: {"intro": "Cuando David huyó a la cueva de Adulam ¿Qué hicieron sus hermanos y toda la casa de su padre?",
         "question": "Cuando David huyó a la cueva de Adulam ¿Qué hicieron sus hermanos y toda la casa de su padre?"},

    12: {"intro": "¿Qué espada le dio el sacerdote a David?",
         "question": "¿Qué espada le dio el sacerdote a David?"},

    13: {"intro": "Menciona al menos una pregunta que le hizo David a Jonatán acerca de la razón por la que Saúl buscaba su vida",
         "question": "Menciona al menos una pregunta que le hizo David a Jonatán acerca de la razón por la que Saúl buscaba su vida"},

    14: {"intro": "¿Qué le respondió Jehová a David cuando le preguntó si debía atacar a los filisteos?",
         "question": "¿Qué le respondió Jehová a David cuando le preguntó si debía atacar a los filisteos?"},

    15: {"intro": "¿Qué le dijo Jehová a David sobre lo que harían con los vecinos de Keila?",
         "question": "¿Qué le dijo Jehová a David sobre lo que harían con los vecinos de Keila?"},

    16: {"intro": "¿Qué hizo Jonatán cuando fue a ver a David en Hores?",
         "question": "¿Qué hizo Jonatán cuando fue a ver a David en Hores?"},

    17: {"intro": "Cuando Saúl volvió de perseguir a los filisteos ¿Dónde le dijeron que estaba David?",
         "question": "Cuando Saúl volvió de perseguir a los filisteos ¿Dónde le dijeron que estaba David?"},

    18: {"intro": "Cuando David estuvo en la cueva de Adulam, ¿Cuántas personas se encontraban ahí?",
         "question": "Cuando David estuvo en la cueva de Adulam, ¿Cuántas personas se encontraban ahí?"},

    19: {"intro": "Menciona al menos dos tipos de personas que se juntaron con David en la cueva de Adulam",
         "question": "Menciona al menos dos tipos de personas que se juntaron con David en la cueva de Adulam"},

    20: {"intro": "¿Qué le pidió Saúl a David acerca de su descendencia?",
         "question": "¿Qué le pidió Saúl a David acerca de su descendencia?"},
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
tk.Label(root, text="Carrera Bíblica 3 de Enero de 2026",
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
