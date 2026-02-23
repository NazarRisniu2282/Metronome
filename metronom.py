import customtkinter as ctk
import winsound

window = ctk.CTk()
window.title("Метроном")
window.geometry("500x400")

metronom_text = ctk.CTkLabel(window, text="Метроном", font=("Arial", 40))
metronom_text.pack()

button_frame = ctk.CTkFrame(window, fg_color="transparent")
button_frame.pack(side=ctk.TOP, pady=20)


is_active = False


def BPM(value):
    current_bmp = int(value)
    bmp_value.configure(text=f"Кількість ударів за хвилину: {current_bmp}")
    if current_bmp < 94:
        new_color = "#44de3c"
    elif 94 <= current_bmp < 148:
        new_color = "#dd7200"
    elif 148 <= current_bmp < 202:
        new_color = "#dd0000"
    minus_button.configure(fg_color=new_color, hover=new_color)
    plus_button.configure(fg_color=new_color, hover=new_color)
    play_button.configure(fg_color=new_color, hover=new_color)
    slider.configure(
        progress_color=new_color,
        button_color=new_color,
        button_hover_color=new_color
    )


def sound():
    if is_active:

        winsound.PlaySound(
            "metronome-tempo-single-sound_G_major.wav",
            winsound.SND_FILENAME | winsound.SND_ASYNC,
        )

        current_bpm = slider.get()
        interval_ms = int((60 / current_bpm) * 1000)

        window.after(interval_ms, sound)


def toggle_metronom():
    global is_active
    is_active = not is_active
    if is_active:
        play_button.configure(text="ЗАКІНЧИТИ", fg_color="red", hover="red")
        sound()
    else:
        play_button.configure(text="ПОЧАТИ", fg_color="green", hover="green")


def add_BMP():
    current_bmp = slider.get()
    slider.set(current_bmp + 1)
    BPM(current_bmp + 1)


def minus_BMP():
    current_bmp = slider.get()
    slider.set(current_bmp - 1)
    BPM(current_bmp - 1)


bmp_value = ctk.CTkLabel(
    button_frame, text="Кількість ударів на хвилину: 40", font=("Arial", 16)
)
bmp_value.pack(pady=30)


minus_button = ctk.CTkButton(
    button_frame,
    text="-",
    height=30,
    width=30,
    font=("Arial", 20),
    command=minus_BMP,
    corner_radius=30,
)
minus_button.pack(side=ctk.LEFT, padx=5)


slider = ctk.CTkSlider(
    button_frame,
    from_=40,
    to=190,
    orientation="horizontal",
    command=BPM,
)
slider.set(40)
slider.pack(side=ctk.LEFT)


plus_button = ctk.CTkButton(
    button_frame,
    text="+",
    height=30,
    width=30,
    font=("Arial", 20),
    command=add_BMP,
    corner_radius=30,
)
plus_button.pack(side=ctk.RIGHT, padx=5)


play_button = ctk.CTkButton(
    window,
    text="ПОЧАТИ",
    height=50,
    width=100,
    font=("Arial", 20),
    command=toggle_metronom,
    corner_radius=10,
    fg_color="green",
)
play_button.pack()

window.mainloop()
