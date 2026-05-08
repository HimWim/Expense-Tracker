import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from ui.sidebar import Sidebar
from database.db_manager import init_db
import sys
import os

# Views (we will create these next)
from ui.views.dashboard import DashboardView
from ui.views.add_tx import AddTransactionView
from ui.views.history import HistoryView
from ui.views.sync import SyncView
# from ui.views.settings import SettingsView

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Personal Expense Tracker")
        self.geometry("1100x700")
        self.minsize(900, 600)
        
        # Configure grid layout (1 row, 2 columns: sidebar and main content)
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Initialize Database
        init_db()

        # Sidebar
        self.sidebar = Sidebar(self, command=self.change_view)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        # Main content area
        self.main_content = ctk.CTkFrame(self, fg_color="transparent")
        self.main_content.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)
        self.main_content.grid_rowconfigure(0, weight=1)
        self.main_content.grid_columnconfigure(0, weight=1)

        # Dictionary to hold the views
        self.views = {}

        # Initialize views
        self.setup_views()

        # Set default view
        self.sidebar.select_button("Dashboard")
        self.change_view("Dashboard")

    def setup_views(self):
        self.views["Dashboard"] = DashboardView(self.main_content)
        self.views["Add Transaction"] = AddTransactionView(self.main_content, self.refresh_views)
        self.views["History"] = HistoryView(self.main_content, self.refresh_views)
        self.views["Export/Import"] = SyncView(self.main_content, self.refresh_views)
        # self.views["Settings"] = SettingsView(self.main_content)

        for view in self.views.values():
            view.grid(row=0, column=0, sticky="nsew")

    def change_view(self, view_name: str):
        if view_name in self.views:
            # Hide all views
            for view in self.views.values():
                view.grid_remove()
            # Show the selected view
            view_to_show = self.views[view_name]
            view_to_show.grid(row=0, column=0, sticky="nsew")
            # Trigger refresh if view supports it
            if hasattr(view_to_show, 'refresh'):
                view_to_show.refresh()

    def refresh_views(self):
        """Called when data changes to refresh active views."""
        # For simplicity, we just trigger refresh on all views that need it
        if hasattr(self.views["Dashboard"], 'refresh'):
            self.views["Dashboard"].refresh()
        if hasattr(self.views["History"], 'refresh'):
            self.views["History"].refresh()
