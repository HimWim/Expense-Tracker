import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import DateEntry
from services.transaction_svc import TransactionService
from utils.constants import TIME_FILTERS, TRANSACTION_TYPES
from utils.helpers import format_currency

class HistoryView(ctk.CTkFrame):
    def __init__(self, master, refresh_callback, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        self.refresh_callback = refresh_callback
        
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Header
        self.header_label = ctk.CTkLabel(self, text="Transaction History", font=ctk.CTkFont(size=24, weight="bold"))
        self.header_label.grid(row=0, column=0, padx=20, pady=(0, 20), sticky="w")

        # Filters Frame
        self.filter_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.filter_frame.grid(row=0, column=0, sticky="e", padx=20)

        self._create_filters()

        # Treeview (Table) Frame
        self.table_frame = ctk.CTkFrame(self, fg_color=("gray85", "gray20"))
        self.table_frame.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="nsew")
        self.table_frame.grid_rowconfigure(0, weight=1)
        self.table_frame.grid_columnconfigure(0, weight=1)

        self._create_table()

        # Summary Frame (Total Expense, Total Sent, Total Received)
        self.summary_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.summary_frame.grid(row=2, column=0, padx=20, pady=(0, 10), sticky="w")
        
        self.total_received_label = ctk.CTkLabel(self.summary_frame, text="Total Received: ₹0.00", text_color="#2ecc71", font=ctk.CTkFont(size=14, weight="bold"))
        self.total_received_label.pack(side="left", padx=(0, 20))
        
        self.total_sent_label = ctk.CTkLabel(self.summary_frame, text="Total Sent: ₹0.00", text_color="#e74c3c", font=ctk.CTkFont(size=14, weight="bold"))
        self.total_sent_label.pack(side="left", padx=(0, 20))

        self.net_balance_label = ctk.CTkLabel(self.summary_frame, text="Net Balance: ₹0.00", text_color="white", font=ctk.CTkFont(size=14, weight="bold"))
        self.net_balance_label.pack(side="left", padx=(0, 20))

        # Actions Frame (Delete / Edit buttons)
        self.action_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.action_frame.grid(row=3, column=0, padx=20, pady=(0, 20), sticky="w")
        
        self.delete_btn = ctk.CTkButton(self.action_frame, text="Delete Selected", fg_color="#e74c3c", hover_color="#c0392b", command=self.delete_selected)
        self.delete_btn.pack(side="left", padx=(0, 10))

        self.refresh()

    def _create_filters(self):
        # Time Filter
        self.time_var = ctk.StringVar(value="All Time")
        self.time_combo = ctk.CTkComboBox(self.filter_frame, values=TIME_FILTERS, variable=self.time_var, width=120, command=self._on_time_filter_change)
        self.time_combo.pack(side="left", padx=5)

        # Custom Range Dates (Hidden by default)
        self.custom_range_frame = ctk.CTkFrame(self.filter_frame, fg_color="transparent")
        
        self.start_date_entry = DateEntry(self.custom_range_frame, width=12, font=('Inter', 12), background='darkblue', foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd')
        self.start_date_entry.pack(side="left", padx=5)
        self.start_date_entry.bind("<<DateEntrySelected>>", lambda e: self.refresh())
        
        ctk.CTkLabel(self.custom_range_frame, text="to").pack(side="left")
        
        self.end_date_entry = DateEntry(self.custom_range_frame, width=12, font=('Inter', 12), background='darkblue', foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd')
        self.end_date_entry.pack(side="left", padx=5)
        self.end_date_entry.bind("<<DateEntrySelected>>", lambda e: self.refresh())

        # Type Filter
        self.type_var = ctk.StringVar(value="All")
        self.type_combo = ctk.CTkComboBox(self.filter_frame, values=["All"] + TRANSACTION_TYPES, variable=self.type_var, width=100, command=lambda e: self.refresh())
        self.type_combo.pack(side="left", padx=5)

        # Search Bar
        self.search_var = ctk.StringVar()
        self.search_entry = ctk.CTkEntry(self.filter_frame, placeholder_text="Search...", textvariable=self.search_var, width=150)
        self.search_entry.pack(side="left", padx=5)
        self.search_entry.bind("<KeyRelease>", lambda e: self.refresh())

    def _on_time_filter_change(self, choice):
        if choice == "Custom Range":
            self.custom_range_frame.pack(side="left", before=self.type_combo, padx=5)
        else:
            self.custom_range_frame.pack_forget()
        self.refresh()

    def _create_table(self):
        # Treeview Style for Dark Mode
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", 
                        background="#2b2b2b", 
                        foreground="white", 
                        rowheight=35, 
                        font=('Inter', 12),
                        fieldbackground="#2b2b2b", 
                        borderwidth=0)
        style.map("Treeview", background=[("selected", "#3a7ebf")])
        style.configure("Treeview.Heading", background="#333333", foreground="white", relief="flat", font=('Inter', 10, 'bold'))
        style.map("Treeview.Heading", background=[("active", "#3a7ebf")])

        columns = ("ID", "Date", "Type", "Person", "Category", "Reason", "Amount")
        self.tree = ttk.Treeview(self.table_frame, columns=columns, show="headings", style="Treeview")
        
        self.tree.heading("ID", text="ID")
        self.tree.heading("Date", text="Date")
        self.tree.heading("Type", text="Type")
        self.tree.heading("Person", text="Person/Entity")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Reason", text="Reason")
        self.tree.heading("Amount", text="Amount")

        self.tree.column("ID", width=50, anchor="center")
        self.tree.column("Date", width=100, anchor="center")
        self.tree.column("Type", width=80, anchor="center")
        self.tree.column("Person", width=150, anchor="w")
        self.tree.column("Category", width=100, anchor="center")
        self.tree.column("Reason", width=150, anchor="w")
        self.tree.column("Amount", width=100, anchor="e")

        # Scrollbar
        scrollbar = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

    def refresh(self):
        # Clear table
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Get all transactions
        all_txs = TransactionService.get_all_transactions()
        
        # Apply filters
        start_d = self.start_date_entry.get() if self.time_var.get() == "Custom Range" else ""
        end_d = self.end_date_entry.get() if self.time_var.get() == "Custom Range" else ""
        
        filtered_txs = TransactionService.filter_transactions(
            all_txs,
            time_filter=self.time_var.get(),
            type_filter=self.type_var.get(),
            search_query=self.search_var.get(),
            start_date=start_d,
            end_date=end_d
        )

        total_received = 0.0
        total_sent = 0.0

        for tx in filtered_txs:
            if tx.type == "Received":
                total_received += tx.amount
            elif tx.type == "Sent":
                total_sent += tx.amount
                
            amount_str = format_currency(tx.amount)
            self.tree.insert("", "end", values=(
                tx.id, tx.date, tx.type, tx.person_name, tx.category, tx.reason, amount_str
            ))

        net_balance = total_received - total_sent
        self.total_received_label.configure(text=f"Total Received: {format_currency(total_received)}")
        self.total_sent_label.configure(text=f"Total Sent: {format_currency(total_sent)}")
        self.net_balance_label.configure(
            text=f"Net Balance: {format_currency(net_balance)}",
            text_color="#2ecc71" if net_balance >= 0 else "#e74c3c"
        )

    def delete_selected(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a transaction to delete.")
            return

        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this transaction?"):
            item_values = self.tree.item(selected_item[0], "values")
            tx_id = int(item_values[0])
            
            if TransactionService.delete_transaction(tx_id):
                messagebox.showinfo("Success", "Transaction deleted.")
                self.refresh()
                if self.refresh_callback:
                    self.refresh_callback()
            else:
                messagebox.showerror("Error", "Failed to delete transaction.")
