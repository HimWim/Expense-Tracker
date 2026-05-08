import customtkinter as ctk
from ui.app import App
import os
from utils.constants import THEME_COLOR

if __name__ == "__main__":
    # Ensure exports dir exists
    os.makedirs("exports", exist_ok=True)
    
    # Set theme
    ctk.set_appearance_mode("Dark")
    ctk.set_default_color_theme(THEME_COLOR)
    
    # Run app
    app = App()
    app.mainloop()
