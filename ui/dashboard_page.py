import customtkinter as ctk

def open_dashboard(root):
    dash = ctk.CTkToplevel()
    dash.title("Dashboard")
    dash.geometry("700x500")

    def logout():
        dash.destroy()
        root.deiconify()

    # Navbar
    navbar = ctk.CTkFrame(dash, height=80, corner_radius=10)
    navbar.pack(fill="x", pady=5, padx=10)

    navbar.pack_propagate(False)

    ctk.CTkLabel(navbar, 
                 text="AlgoController",
                   font=("Arial", 16, "bold")
                   ).pack(side="left", padx=10)
    # logout button
    ctk.CTkButton(navbar,
                   text="Logout",
                     command=logout, 
                     corner_radius=15,
                     hover_color="red",
                     width=70
                     ).pack(side="right", padx=3, pady=10)

    # Main Content
    main = ctk.CTkFrame(dash, corner_radius=10)
    main.pack(fill="both", expand=True, padx=10, pady=10)


    row=ctk.CTkFrame(main, fg_color="transparent")
    row.pack(fill="x", pady=10)

# this is card 1 and card 2 in the dashboard
    card1 = ctk.CTkFrame(row, border_width=1, border_color="red", height=150, corner_radius=10)
    card1.pack(side="left", fill="both", expand=True, padx=5)

# here will the labels come for card 1
    ctk.CTkLabel(card1, text="AlgoController Connection", font=("Arial", 16)).pack(pady=40)



# this is card 2 in the dashboard
    card2 = ctk.CTkFrame(row,  border_width=1, border_color="blue", height=150, corner_radius=10)
    card2.pack(side="left", fill="both", expand=True, padx=5)

# here will the labels come for card 2
    ctk.CTkLabel(card2, text="Broker Connection", font=("Arial", 16)).pack(pady=40)

    # ctk.CTkLabel(card, text="Dashboard Box", font=("Arial", 16)).pack(pady=40)

# ?=========================
#* Broker congiguration   ////                                        
#?*=========================

    row2=ctk.CTkFrame(main, fg_color="transparent")
    row2.pack(fill="x", pady=10)

    card3 = ctk.CTkFrame(row2,  border_width=1, border_color="green", height=150, corner_radius=10)
    card3.pack(side="left", fill="both", expand=True, padx=5)

    ctk.CTkLabel(card3, text="Broker Configuration", font=("Arial", 16)).pack(pady=40)


#* ==========================================
# this is form container form
# ?==========================================================
    row3 =ctk.CTkFrame(main, fg_color="transparent")
    row3.pack(fill="x", pady=10)

        # form box 
    form_box=ctk.CTkFrame(row3, corner_radius=10, border_width=1, border_color="blue")
    form_box.pack(fill="x", padx=5, pady=5)

    # input box container for form 
    input_box = ctk.CTkFrame(form_box, fg_color="transparent")
    input_box.pack(fill="x", pady=10)
# entery point 1
    entry1 = ctk.CTkEntry(input_box, width=200, placeholder_text="Client ID")
    entry1.pack(side="left", expand=True, fill="x", padx=10)
# entery point 2    
    entry2 = ctk.CTkEntry(input_box, width=200, placeholder_text="API ID")
    entry2.pack(side="left", expand=True, fill="x", padx=10)

    ctk.CTkButton(form_box, text="Submit", corner_radius=5).pack(pady=10)

    
# ?==========================================================   
# this is logs container
#* ==========================================
    row4=ctk.CTkFrame(main, fg_color="transparent")
    row4.pack(fill="x", pady=10)

    card4 = ctk.CTkFrame(row4,  border_width=1, border_color="yellow", height=150, corner_radius=10)
    card4.pack(side="left", fill="both", expand=True, padx=5)

    ctk.CTkLabel(card4, text="Logs", font=("Arial", 16)).pack(pady=40)
