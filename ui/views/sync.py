import customtkinter as ctk
import os
from tkinter import filedialog, messagebox
from services.excel_svc import ExcelService
from services.transaction_svc import TransactionService

class SyncView(ctk.CTkFrame):
    def __init__(self, master, refresh_callback, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.refresh_callback = refresh_callback
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Header
        self.header_label = ctk.CTkLabel(self, text="Export & Import Data", font=ctk.CTkFont(size=24, weight="bold"))
        self.header_label.grid(row=0, column=0, padx=20, pady=(0, 20), sticky="w")

        # Container
        self.content_frame = ctk.CTkFrame(self, fg_color=("gray85", "gray20"), corner_radius=10)
        self.content_frame.grid(row=1, column=0, padx=20, sticky="nwe")
        self.content_frame.grid_columnconfigure(0, weight=1)

        # Export Section
        self.export_label = ctk.CTkLabel(self.content_frame, text="Export to Excel", font=ctk.CTkFont(size=16, weight="bold"))
        self.export_label.grid(row=0, column=0, padx=20, pady=(20, 5), sticky="w")
        
        self.export_desc = ctk.CTkLabel(self.content_frame, text="Export all your transactions to an Excel (.xlsx) file.")
        self.export_desc.grid(row=1, column=0, padx=20, pady=(0, 10), sticky="w")
        
        self.export_btn = ctk.CTkButton(self.content_frame, text="Export Data", command=self.export_data)
        self.export_btn.grid(row=2, column=0, padx=20, pady=(0, 20), sticky="w")

        # Separator
        self.separator = ctk.CTkFrame(self.content_frame, height=2, fg_color="gray30")
        self.separator.grid(row=3, column=0, sticky="ew", padx=20, pady=10)

        # Import Section
        self.import_label = ctk.CTkLabel(self.content_frame, text="Import from Excel", font=ctk.CTkFont(size=16, weight="bold"))
        self.import_label.grid(row=4, column=0, padx=20, pady=(10, 5), sticky="w")
        
        self.import_desc = ctk.CTkLabel(self.content_frame, text="Import transactions from an Excel file. Make sure columns match the export format.")
        self.import_desc.grid(row=5, column=0, padx=20, pady=(0, 10), sticky="w")
        
        self.import_btn = ctk.CTkButton(self.content_frame, text="Import Data", command=self.import_data)
        self.import_btn.grid(row=6, column=0, padx=20, pady=(0, 20), sticky="w")

    def export_data(self):
        transactions = TransactionService.get_all_transactions()
        if not transactions:
            messagebox.showinfo("Info", "No transactions to export.")
            return
            
        filepath = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            title="Save Export File",
            initialfile="expense_tracker_export.xlsx"
        )
        if filepath:
            success = ExcelService.export_to_excel(transactions, filepath)
            if success:
                messagebox.showinfo("Success", f"Data exported successfully to\n{filepath}")
            else:
                messagebox.showerror("Error", "Failed to export data. See console for details.")

    def import_data(self):
        filepath = filedialog.askopenfilename(
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            title="Select File to Import"
        )
        if filepath:
            imported_count = ExcelService.import_from_excel(filepath)
            if imported_count >= 0:
                messagebox.showinfo("Success", f"Successfully imported {imported_count} transactions.")
                if self.refresh_callback:
                    self.refresh_callback()
            else:
                messagebox.showerror("Error", "Failed to import data. Ensure file format is correct.")
