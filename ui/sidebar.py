import customtkinter as ctk

class Sidebar(ctk.CTkFrame):
    def __init__(self, master, command=None, **kwargs):
        super().__init__(master, width=200, corner_radius=0, **kwargs)
        self.command = command
        self.buttons = []

        self.grid_rowconfigure(6, weight=1) # Spacer before bottom button

        # App Logo / Title
        self.logo_label = ctk.CTkLabel(self, text="Expense Tracker", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 30))

        # Navigation Buttons
        nav_items = ["Dashboard", "Add Transaction", "History", "Export/Import"] #, "Settings"]
        
        for i, item in enumerate(nav_items):
            btn = ctk.CTkButton(
                self, 
                text=item, 
                fg_color="transparent", 
                text_color=("gray10", "gray90"), 
                hover_color=("gray70", "gray30"),
                anchor="w",
                command=lambda name=item: self.on_button_click(name)
            )
            btn.grid(row=i+1, column=0, padx=20, pady=5, sticky="ew")
            self.buttons.append((item, btn))

    def on_button_click(self, name):
        self.select_button(name)
        if self.command:
            self.command(name)

    def select_button(self, name):
        for btn_name, btn in self.buttons:
            if btn_name == name:
                btn.configure(fg_color=("gray75", "gray25"))
            else:
                btn.configure(fg_color="transparent")
