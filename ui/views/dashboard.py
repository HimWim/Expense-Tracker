import customtkinter as ctk
from ui.components.cards import StatCard
from ui.components.charts import PieChartCanvas, BarChartCanvas
from services.transaction_svc import TransactionService
from services.analytics_svc import AnalyticsService
from utils.constants import INCOME_COLOR, EXPENSE_COLOR
from utils.helpers import format_currency

class DashboardView(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Header
        self.header_label = ctk.CTkLabel(self, text="Dashboard", font=ctk.CTkFont(size=24, weight="bold"))
        self.header_label.grid(row=0, column=0, padx=20, pady=(0, 20), sticky="w")

        # Scrollable content area
        self.scrollable_frame = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scrollable_frame.grid(row=1, column=0, sticky="nsew")
        self.scrollable_frame.grid_columnconfigure((0, 1, 2), weight=1)

        # Cards container
        self.cards_frame = ctk.CTkFrame(self.scrollable_frame, fg_color="transparent")
        self.cards_frame.grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0, 20))
        self.cards_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)

        self.cards = {}
        self._init_cards()

        # Charts container
        self.charts_frame = ctk.CTkFrame(self.scrollable_frame, fg_color="transparent")
        self.charts_frame.grid(row=1, column=0, columnspan=3, sticky="nsew")
        self.charts_frame.grid_columnconfigure((0, 1), weight=1)
        self.charts_frame.grid_rowconfigure(0, weight=1)

        self.pie_chart_container = ctk.CTkFrame(self.charts_frame, fg_color=("gray85", "gray20"), corner_radius=10)
        self.pie_chart_container.grid(row=0, column=0, padx=(0, 10), sticky="nsew")

        self.bar_chart_container = ctk.CTkFrame(self.charts_frame, fg_color=("gray85", "gray20"), corner_radius=10)
        self.bar_chart_container.grid(row=0, column=1, padx=(10, 0), sticky="nsew")

        self.refresh()

    def _init_cards(self):
        card_configs = [
            ("net_balance", "Net Balance", 0, 0),
            ("total_received", "Total Received", 0, 1),
            ("total_sent", "Total Sent", 0, 2),
            ("monthly_sent", "This Month Expenses", 0, 3)
        ]
        for key, title, r, c in card_configs:
            color = INCOME_COLOR if "received" in key or key == "net_balance" else EXPENSE_COLOR
            if key == "net_balance": color = "white"
            card = StatCard(self.cards_frame, title=title, value="₹0.00", color=color)
            card.grid(row=r, column=c, padx=10, sticky="ew")
            self.cards[key] = card

    def refresh(self):
        transactions = TransactionService.get_all_transactions()
        metrics = AnalyticsService.get_dashboard_metrics(transactions)

        # Update cards
        self.cards["net_balance"].update_value(format_currency(metrics["net_balance"]))
        self.cards["net_balance"].value_label.configure(text_color=INCOME_COLOR if metrics["net_balance"] >= 0 else EXPENSE_COLOR)
        
        self.cards["total_received"].update_value(format_currency(metrics["total_received"]))
        self.cards["total_sent"].update_value(format_currency(metrics["total_sent"]))
        self.cards["monthly_sent"].update_value(format_currency(metrics["monthly_sent"]))

        # Update Charts
        for widget in self.pie_chart_container.winfo_children():
            widget.destroy()
        for widget in self.bar_chart_container.winfo_children():
            widget.destroy()

        cat_data = AnalyticsService.get_expenses_by_category(transactions)
        trend_data = AnalyticsService.get_monthly_trends(transactions)

        PieChartCanvas(self.pie_chart_container, cat_data, "Expenses by Category").pack(fill="both", expand=True, padx=10, pady=10)
        BarChartCanvas(self.bar_chart_container, trend_data, "Monthly Income vs Expense").pack(fill="both", expand=True, padx=10, pady=10)
