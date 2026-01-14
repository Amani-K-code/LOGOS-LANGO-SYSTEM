import tkinter as tk
import qrcode
from PIL import Image, ImageTk

# ------------------ COLORS ------------------
GOLD = "#F2B705"
BLUE = "#0B2C4D"
WHITE = "#FAFAFA"

# ------------------ QR GENERATION ------------------
def generate_qr():
    name = name_entry.get().strip().upper()
    role = role_entry.get().strip().upper()

    if not name or not role:
        status_label.config(
            text="Please enter both Staff Name and Role.",
            fg="red"
        )
        return

    qr_text = f"NAME: {name}\nROLE: {role}"

    img = qrcode.make(qr_text)
    filename = f"{name.replace(' ', '_')}_QR.png"
    img.save(filename)

    status_label.config(
        text=f"QR Code generated successfully!\nSaved as: {filename}",
        fg=BLUE
    )

    name_entry.delete(0, tk.END)
    role_entry.delete(0, tk.END)

# ------------------ MAIN WINDOW ------------------
root = tk.Tk()
root.title("Logos Christian School | QR Code Generator")
root.geometry("580x700")
root.configure(bg=WHITE)
root.resizable(False, False)

# ------------------ LOGO ------------------
logo_img = Image.open("scs-logo-removebg-preview.png")
logo_img = logo_img.resize((110, 110))
logo = ImageTk.PhotoImage(logo_img)

tk.Label(root, image=logo, bg=WHITE).pack(pady=15)

# ------------------ WELCOME TEXT ------------------
tk.Label(
    root,
    text="LOGOS CHRISTIAN SCHOOL",
    font=("Arial", 10, "bold"),
    fg="black",
    bg=WHITE
).pack(pady=3)

tk.Label(
    root,
    text="LOGOS LANGO SYSTEM",
    font=("Arial", 22, "bold"),
    fg=BLUE,
    bg=WHITE
).pack(pady=10)

# ------------------ SCHOOL NAME ------------------
tk.Label(
    root,
    text="Welcome to the Staff Lango QR Code Check in/out",
    font=("Arial", 11),
    fg="black",
    bg=WHITE
).pack(pady=5)

# ------------------ FORM ------------------
form = tk.Frame(root, bg=WHITE)
form.pack(pady=30)

tk.Label(
    form,
    text="Staff Name",
    font=("Arial", 11, "bold"),
    fg=BLUE,
    bg=WHITE
).grid(row=0, column=0, sticky="w")

name_entry = tk.Entry(form, width=42, font=("Arial", 11))
name_entry.grid(row=1, column=0, pady=8)

tk.Label(
    form,
    text="Role",
    font=("Arial", 11, "bold"),
    fg=BLUE,
    bg=WHITE
).grid(row=2, column=0, sticky="w")

role_entry = tk.Entry(form, width=42, font=("Arial", 11))
role_entry.grid(row=3, column=0, pady=8)

# ------------------ BUTTON ------------------
tk.Button(
    root,
    text="Generate Staff QR Code",
    command=generate_qr,
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 12, "bold"),
    width=28,
    height=2
).pack(pady=20)

# ------------------ STATUS MESSAGE ------------------
status_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    bg=WHITE,
    justify="center"
)
status_label.pack(pady=20)

root.mainloop()


