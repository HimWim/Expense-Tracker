import customtkinter as ctk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib

matplotlib.use('TkAgg')

class PieChartCanvas(ctk.CTkFrame):
    def __init__(self, master, data: dict, title: str, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        self.figure = plt.Figure(figsize=(4, 4), dpi=100)
        self.figure.patch.set_alpha(0.0) # transparent background
        self.ax = self.figure.add_subplot(111)
        self.ax.set_title(title, color='white')
        
        if data:
            labels = list(data.keys())
            sizes = list(data.values())
            # Basic dark theme friendly colors
            colors = ['#ff9999','#66b3ff','#99ff99','#ffcc99', '#c2c2f0','#ffb3e6']
            self.ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90,
                        textprops={'color':"w"})
            self.ax.axis('equal')
        else:
            self.ax.text(0.5, 0.5, 'No Data', color='white', ha='center', va='center')

        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

class BarChartCanvas(ctk.CTkFrame):
    def __init__(self, master, data: dict, title: str, **kwargs):
        super().__init__(master, fg_color="transparent", **kwargs)
        
        self.figure = plt.Figure(figsize=(5, 4), dpi=100)
        self.figure.patch.set_alpha(0.0)
        self.ax = self.figure.add_subplot(111)
        
        self.ax.set_title(title, color='white')
        self.ax.tick_params(colors='white')
        for spine in self.ax.spines.values():
            spine.set_edgecolor('white')

        if data:
            months = list(data.keys())
            received = [d["Received"] for d in data.values()]
            sent = [d["Sent"] for d in data.values()]
            
            x = range(len(months))
            width = 0.35
            
            self.ax.bar([i - width/2 for i in x], received, width, label='Received', color='#2ecc71')
            self.ax.bar([i + width/2 for i in x], sent, width, label='Sent', color='#e74c3c')
            
            self.ax.set_xticks(x)
            self.ax.set_xticklabels(months)
            self.ax.legend()
        else:
            self.ax.text(0.5, 0.5, 'No Data', color='white', ha='center', va='center')

        self.canvas = FigureCanvasTkAgg(self.figure, master=self)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
