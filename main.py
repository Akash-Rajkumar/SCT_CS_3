import customtkinter as ctk
import re

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# --- Password Strength Logic ---
def check_strength():
    password = password_entry.get()

    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # --- Strength Result ---
    if score <= 2:
        result_label.configure(text="Weak ❌", text_color="red")
        progress.set(0.3)
    elif score <= 4:
        result_label.configure(text="Medium ⚠️", text_color="orange")
        progress.set(0.6)
    else:
        result_label.configure(text="Strong 🔥", text_color="green")
        progress.set(1.0)


# --- App ---
app = ctk.CTk()
app.geometry("500x400")
app.title("Password Strength Checker")

# --- Title ---
ctk.CTkLabel(app, text="🔐 Password Strength Checker",
             font=("Arial", 20, "bold")).pack(pady=20)

# --- Input ---
password_entry = ctk.CTkEntry(
    app,
    width=300,
    height=40,
    placeholder_text="Enter password",
    show="*"
)
password_entry.pack(pady=10)

# --- Button ---
check_btn = ctk.CTkButton(
    app,
    text="Check Strength",
    width=200,
    height=40,
    fg_color="#1f6aa5",
    hover_color="#144870",
    command=check_strength
)
check_btn.pack(pady=15)

# --- Result Label ---
result_label = ctk.CTkLabel(app, text="", font=("Arial", 16))
result_label.pack(pady=10)

# --- Progress Bar ---
progress = ctk.CTkProgressBar(app, width=300)
progress.pack(pady=10)
progress.set(0)

# --- Run ---
app.mainloop()