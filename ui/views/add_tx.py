import customtkinter as ctk
from datetime import date
from tkcalendar import DateEntry
from utils.constants import TRANSACTION_TYPES, CATEGORIES
from services.transaction_svc import TransactionService
from tkinter import messagebox

class AddTransactionView(ctk.CTkFrame):
    def __init__(self, master, refresh_callback, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.refresh_callback = refresh_callback
        
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Header
        self.header_label = ctk.CTkLabel(self, text="Add Transaction", font=ctk.CTkFont(size=24, weight="bold"))
        self.header_label.grid(row=0, column=0, padx=20, pady=(0, 20), sticky="w")

        # Form Container
        self.form_frame = ctk.CTkFrame(self, fg_color=("gray85", "gray20"), corner_radius=10)
        self.form_frame.grid(row=1, column=0, padx=20, sticky="nwe")
        self.form_frame.grid_columnconfigure((0, 1), weight=1)

        # Form Fields
        self._create_form()

    def _create_form(self):
        # Type
        ctk.CTkLabel(self.form_frame, text="Type:").grid(row=0, column=0, padx=20, pady=(20, 5), sticky="w")
        self.type_var = ctk.StringVar(value="Sent")
        self.type_dropdown = ctk.CTkOptionMenu(self.form_frame, values=TRANSACTION_TYPES, variable=self.type_var)
        self.type_dropdown.grid(row=0, column=1, padx=20, pady=(20, 5), sticky="ew")

        # Amount
        ctk.CTkLabel(self.form_frame, text="Amount:").grid(row=1, column=0, padx=20, pady=5, sticky="w")
        self.amount_entry = ctk.CTkEntry(self.form_frame, placeholder_text="0.00")
        self.amount_entry.grid(row=1, column=1, padx=20, pady=5, sticky="ew")

        # Person Name
        ctk.CTkLabel(self.form_frame, text="Person / Entity Name:").grid(row=2, column=0, padx=20, pady=5, sticky="w")
        self.person_entry = ctk.CTkEntry(self.form_frame, placeholder_text="John Doe")
        self.person_entry.grid(row=2, column=1, padx=20, pady=5, sticky="ew")

        # Category
        ctk.CTkLabel(self.form_frame, text="Category:").grid(row=3, column=0, padx=20, pady=5, sticky="w")
        self.cat_var = ctk.StringVar(value="Others")
        self.cat_dropdown = ctk.CTkOptionMenu(self.form_frame, values=CATEGORIES, variable=self.cat_var)
        self.cat_dropdown.grid(row=3, column=1, padx=20, pady=5, sticky="ew")

        # Reason / Description
        ctk.CTkLabel(self.form_frame, text="Reason / Description:").grid(row=4, column=0, padx=20, pady=5, sticky="w")
        self.reason_entry = ctk.CTkEntry(self.form_frame, placeholder_text="Dinner")
        self.reason_entry.grid(row=4, column=1, padx=20, pady=5, sticky="ew")

        # Date
        ctk.CTkLabel(self.form_frame, text="Date:").grid(row=5, column=0, padx=20, pady=5, sticky="w")
        self.date_entry = DateEntry(self.form_frame, width=15, font=('Inter', 14), background='darkblue', foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd')
        self.date_entry.grid(row=5, column=1, padx=20, pady=5, sticky="ew")

        # Buttons
        self.btn_frame = ctk.CTkFrame(self.form_frame, fg_color="transparent")
        self.btn_frame.grid(row=6, column=0, columnspan=2, pady=20)

        self.save_btn = ctk.CTkButton(self.btn_frame, text="Save Transaction", command=self.save_transaction)
        self.save_btn.pack(side="left", padx=10)

        self.clear_btn = ctk.CTkButton(self.btn_frame, text="Clear", fg_color="gray", hover_color="darkgray", command=self.clear_form)
        self.clear_btn.pack(side="left", padx=10)

    def save_transaction(self):
        t_type = self.type_var.get()
        amount_str = self.amount_entry.get()
        person = self.person_entry.get()
        category = self.cat_var.get()
        reason = self.reason_entry.get()
        date_str = self.date_entry.get()

        if not person or not amount_str or not date_str:
            messagebox.showerror("Validation Error", "Amount, Person Name, and Date are required.")
            return

        try:
            amount = float(amount_str)
            if amount < 0:
                raise ValueError("Amount cannot be negative.")
        except ValueError:
            messagebox.showerror("Validation Error", "Please enter a valid positive number for amount.")
            return

        # Basic date validation
        try:
            date.fromisoformat(date_str)
        except ValueError:
            messagebox.showerror("Validation Error", "Invalid date format. Use YYYY-MM-DD.")
            return

        try:
            TransactionService.add_transaction(t_type, person, reason, category, amount, date_str)
            messagebox.showinfo("Success", "Transaction saved successfully!")
            self.clear_form()
            if self.refresh_callback:
                self.refresh_callback()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save transaction: {e}")

    def clear_form(self):
        self.type_var.set("Sent")
        self.amount_entry.delete(0, 'end')
        self.person_entry.delete(0, 'end')
        self.cat_var.set("Others")
        self.reason_entry.delete(0, 'end')
        self.date_entry.set_date(date.today())
