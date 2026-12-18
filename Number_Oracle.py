import random
from tkinter import messagebox
from customtkinter import CTk, CTkComboBox, CTkButton, CTkLabel, CTkEntry

# = = = = = = = Widget Configuration = = = = = = =

windows = CTk()
windows.title("Number Oracle")
windows.geometry("400x450")
windows.minsize(400, 450)
windows.configure(fg_color="#2D1B2E")
windows.grid_columnconfigure(0, weight=1)
windows.grid_columnconfigure(1, weight=1)
windows.grid_columnconfigure(2, weight=1)

# = = = = = = = GAME VARIABLES = = = = = = =

secret_number = ""
game_active = False
timer_job = None
max_attempts = 5
remaining_attempts = max_attempts
number_length = 3
entries = []

# = = = = = = = DIFFICULTY SETTINGS = = = = = = =
def change_difficulty(choice):

    global max_attempts, remaining_attempts
    global number_length, game_active, timer_job

    if game_active:
        game_active = False
        if timer_job is not None:
            windows.after_cancel(timer_job)
            timer_job = None

        btn_start.configure(text="Start")
        btn_generator.place_forget()

    match choice:

        case "Easy":
            number_length = 3
            max_attempts = 5

        case "Medium":
            number_length = 4
            max_attempts = 7

        case "Hard":
            number_length = 5
            max_attempts = 10

    remaining_attempts = max_attempts
    label_damage.configure(text=str(max_attempts))
    label_time.configure(text="60")

    # Show and hide entries

    positions = {3: [70, 180, 290], 4: [70, 140, 210, 280], 5: [40, 110, 180, 250, 320]}

    for i, entry in enumerate(entries):
        if i < number_length:
            entry.place(x=positions[number_length][i], y=220)

        else:

            entry.place_forget()

    reset_entries()

# = = = = = = = TIMER = = = = = = =
def start_time():

    global timer_job

    if not game_active:
        return

    current_time = int(label_time.cget("text"))
    current_time -= 1

    label_time.configure(text=str(current_time))

    if current_time > 0:

        timer_job = windows.after(1000, start_time)

    else:

        finish_game(f"Time's Up!\nNumber was: {secret_number}")

# = = = = = = = GAME FINISH = = = = = = =
def finish_game(message):

    global game_active, timer_job

    game_active = False

    if timer_job is not None:
        windows.after_cancel(timer_job)
        timer_job = None

    btn_start.configure(text="Start")
    btn_generator.place_forget()

    messagebox.showinfo("Number Oracle", message)


# = = = = = = = RESET ENTRIES = = = = = = =
def reset_entries():

    for entry in entries:

        entry.delete(0, "end")
        entry.insert(0, "?")

        entry.configure(fg_color="#ffffff", text_color="#7b2cbf")


# = = = = = = = BUTTON START = = = = = = =
def btn_start_clicker():

    global secret_number, game_active
    global timer_job, remaining_attempts

    if btn_start.cget("text") == "Start":

        secret_number = str(
            random.randint(10 ** (number_length - 1), (10**number_length) - 1)
        )

        game_active = True

        remaining_attempts = max_attempts

        label_time.configure(text="60")
        label_damage.configure(text=str(remaining_attempts))

        reset_entries()

        btn_start.configure(text="Stop")

        btn_generator.place(x=130, y=380)

        timer_job = windows.after(1000, start_time)

        print("Secret Number:", secret_number)

    else:

        game_active = False

        if timer_job is not None:
            windows.after_cancel(timer_job)
            timer_job = None

        btn_start.configure(text="Start")
        btn_generator.place_forget()


btn_start = CTkButton(
    windows,
    text="Start",
    corner_radius=32,
    font=("Arial", 20, "bold"),
    height=40,
    fg_color="#FB8185",
    border_color="#FFD6A5",
    hover_color="#F43F5E",
    border_width=2,
    width=150,
    command=btn_start_clicker,
)

btn_start.grid(column=1, row=0, pady=20, padx=10)

# = = = = = = = TIMER LABEL = = = = = = =

label_time = CTkLabel(windows, text="60", text_color="#FFD6A5", font=("Arial", 20))

label_time.grid(column=0, row=0, pady=20, padx=(20, 0), sticky="e")

# = = = = = = = DAMAGE LABEL = = = = = = =

label_damage = CTkLabel(windows, text="5", text_color="#FFD6A5", font=("Arial", 20))

label_damage.grid(column=2, row=0, pady=20, padx=(0, 20), sticky="w")

# = = = = = = = COMBOBOX = = = = = = =

combo = CTkComboBox(
    windows,
    values=["Easy", "Medium", "Hard"],
    state="readonly",
    command=change_difficulty,
)

combo.set("Easy")
combo.place(x=135, y=120)

# = = = = = = = ENTRY FUNCTIONS = = = = = = =


def clear_entry(event):

    entry = event.widget

    if entry.get() == "?":
        entry.delete(0, "end")


def restore_entry(event):

    entry = event.widget

    if entry.get() == "":
        entry.insert(0, "?")


def create_entry(x):

    entry = CTkEntry(
        windows,
        width=60,
        height=60,
        fg_color="#ffffff",
        text_color="#7b2cbf",
        font=("Arial", 20),
        justify="center",
    )

    entry.insert(0, "?")
    entry.place(x=x, y=220)

    entry.bind("<Button-1>", clear_entry)
    entry.bind("<FocusOut>", restore_entry)

    entries.append(entry)

    return entry


Entry_first_num_1 = create_entry(70)
Entry_first_num_2 = create_entry(180)
Entry_first_num_3 = create_entry(290)
Entry_first_num_4 = create_entry(280)
Entry_first_num_5 = create_entry(320)
Entry_first_num_4.place_forget()
Entry_first_num_5.place_forget()


# = = = = = = = CHECK NUMBER = = = = = = =

def check_number():

    global remaining_attempts
    if not game_active:
        return
    guess = []

    for entry in entries[:number_length]:

        value = entry.get()

        if len(value) != 1 or not value.isdigit():

            messagebox.showwarning("Warning", "Enter one digit in each box!")
            return

        guess.append(value)

    target = list(secret_number)

    colors = ["#D94848"] * number_length

    used_target = [False] * number_length

    for i in range(number_length):

        if guess[i] == target[i]:

            colors[i] = "#2ECC71"
            used_target[i] = True

    for i in range(number_length):

        if colors[i] == "#2ECC71":
            continue

        for j in range(number_length):

            if not used_target[j] and guess[i] == target[j]:

                colors[i] = "#E5AD35"
                used_target[j] = True
                break

    for i in range(number_length):

        entries[i].configure(fg_color=colors[i], text_color="#ffffff")

    if guess == target:

        finish_game("Congratulations!\nYou Won! 🎉")

        return

    remaining_attempts -= 1

    label_damage.configure(text=str(remaining_attempts))

    if remaining_attempts == 0:

        finish_game(f"Game Over!\nNumber was: {secret_number}")

# = = = = = = = BUTTON GENERATOR = = = = = =

btn_generator = CTkButton(
    windows,
    text="Generate",
    corner_radius=32,
    font=("Arial", 20, "bold"),
    height=40,
    fg_color="#FB8185",
    border_color="#FFD6A5",
    hover_color="#F43F5E",
    border_width=2,
    width=150,
    command=check_number,
)

windows.mainloop()
