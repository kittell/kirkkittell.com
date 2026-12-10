'''User interface for site manager
'''

import tkinter as tk
from tkinter import ttk

class UI:
    '''Handles root of graphical user interface
    '''
    
    def __init__(self) -> None:
        root = tk.Tk()      # Tk root
        root.title("Site Manager")
        root.geometry("800x600")

        # Theme
        try:
            style = ttk.Style(root)
            style.theme_use('clam')
        except tk.TclError:
            pass

        # Mount main window
        main_window = MainWindow(root)

        # Start
        root.mainloop()

        return

class MainWindow(ttk.Frame):
    '''Handles main window of graphical user interface
    '''

    def __init__(self, root: tk.Tk) -> None:
        super().__init__(root)

        self.root = root
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)
        self.grid(row=0, column=0, sticky='nsew')
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

        # Add notebook for tabs
        self.tabs: dict[str, ttk.Frame] = {}
        self.notebook = ttk.Notebook(self)
        self.notebook.grid(row=0, column=0, sticky='nsew')

        # Define tabs
        self.tabs['Dashboard'] = DashboardTab(self.notebook)
        self.tabs['Editor'] = EditorTab(self.notebook)

        # Add tabs to notebook
        for tab_name, tab in self.tabs.items():
            self.notebook.add(tab, text=tab_name)
        
        return

class DashboardTab(ttk.Frame):
    '''Dashboard tab
    '''

    def __init__(self, parent: ttk.Notebook) -> None:
        super().__init__(parent)

        # Counters for grid layout
        r_0: int = -1
        c_0: int = -1

        r_0 += 1
        c_0 += 1
        column_left = ttk.Frame(self)
        column_left.grid(row=r_0, column=c_0, sticky='nsew')
        self.rowconfigure(r_0, weight=1)
        self.columnconfigure(c_0, weight=25)

        ttk.Label(column_left, text="Left Column").grid(row=0, column=0, sticky='nsew')
        column_left.rowconfigure(0, weight=1)
        column_left.columnconfigure(0, weight=1)
        
        c_0 += 1
        column_right = ttk.Frame(self)
        column_right.grid(row=r_0, column=c_0, sticky='nsew')
        self.columnconfigure(c_0, weight=75)

        ttk.Label(column_right, text="Right Column").grid(row=0, column=0, sticky='nsew')
        column_right.rowconfigure(0, weight=1)
        column_right.columnconfigure(0, weight=1)
        

        return

class EditorTab(ttk.Frame):
    '''Tab for editing site content
    '''

    def __init__(self, parent: ttk.Notebook) -> None:
        super().__init__(parent)

        # Counters for grid layout
        r_0: int = -1
        c_0: int = -1

        r_0 += 1
        c_0 += 1
        column_left = ttk.Frame(self)
        column_left.grid(row=r_0, column=c_0, sticky='nsew')
        self.rowconfigure(r_0, weight=1)
        self.columnconfigure(c_0, weight=25)

        ttk.Label(column_left, text="Left Column").grid(row=0, column=0, sticky='nsew')
        column_left.rowconfigure(0, weight=1)
        column_left.columnconfigure(0, weight=1)
        
        c_0 += 1
        column_right = ttk.Frame(self)
        column_right.grid(row=r_0, column=c_0, sticky='nsew')
        self.columnconfigure(c_0, weight=75)

        ttk.Label(column_right, text="Right Column").grid(row=0, column=0, sticky='nsew')
        column_right.rowconfigure(0, weight=1)
        column_right.columnconfigure(0, weight=1)

        return