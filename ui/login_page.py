import customtkinter as ctk
from tkinter import messagebox
from ui.dashboard_page import open_dashboard
from services.port_checker import find_running_port



ctk.set_appearance_mode("system")
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def start_login():
    root = ctk.CTk()



    root.title("AlgoController Login")
    root.geometry("400x400")

    frame = ctk.CTkFrame(root, width=550,height=500, corner_radius=15)
    frame.pack(expand=True, padx=20, pady=20)
    frame.pack_propagate(False)


# *================================================

    def toggle_mode():
        current_mode = ctk.get_appearance_mode()

        if current_mode == "Dark":
            ctk.set_appearance_mode("light")
            toggle_btn.configure(text="☀ ")
        else:
            ctk.set_appearance_mode("dark")
            toggle_btn.configure(text="🌙 ")

    # BUTTON AFTER FUNCTION
    toggle_btn = ctk.CTkButton(
        frame,
        text="🌙",
        width=30,
        height=30,
        corner_radius=15,
        fg_color="#3b82f6",
        hover_color="#2563eb",
        text_color="white",
        command=toggle_mode
    )
    toggle_btn.pack(pady=10)

# *================================================


    ctk.CTkLabel(frame, text="Login", font=("Arial", 24, "bold")).pack(pady=20)

    # ctk.CTkButton(frame, text="dark mode", command=toggle_mode).pack(pady=20)


    entry_user = ctk.CTkEntry(frame, placeholder_text="Username")
    entry_user.pack(pady=10, padx=20)

    entry_pass = ctk.CTkEntry(frame, placeholder_text="Password", show="*")
    entry_pass.pack(pady=10, padx=20)



    def login():
        username = entry_user.get()
        password = entry_pass.get()

        ports = [8000, 5000, 3000, 8080]
        selected_port = find_running_port("127.0.0.1", ports)

        if not selected_port:
            messagebox.showerror("Error", "No backend running ❌")
            return

        if username == "admin" and password == "admin":
            messagebox.showinfo("Success", f"Login Success\nPort: {selected_port}")
            root.withdraw()
            open_dashboard(root)
        else:
            messagebox.showerror("Error", "Invalid Credentials")

    ctk.CTkButton(frame, text="Login", command=login, corner_radius=20).pack(pady=20)

    root.mainloop()