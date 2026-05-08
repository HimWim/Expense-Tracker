import customtkinter as ctk

class StatCard(ctk.CTkFrame):
    def __init__(self, master, title: str, value: str, color: str = "white", **kwargs):
        super().__init__(master, corner_radius=10, fg_color=("gray85", "gray20"), **kwargs)
        
        self.title_label = ctk.CTkLabel(self, text=title, font=ctk.CTkFont(size=14))
        self.title_label.pack(padx=20, pady=(15, 5), anchor="w")
        
        self.value_label = ctk.CTkLabel(self, text=value, font=ctk.CTkFont(size=24, weight="bold"), text_color=color)
        self.value_label.pack(padx=20, pady=(0, 15), anchor="w")

    def update_value(self, new_value: str):
        self.value_label.configure(text=new_value)
