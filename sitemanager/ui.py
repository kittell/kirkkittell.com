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
        column__left = ttk.Frame(self)
        column__left.grid(row=r_0, column=c_0, sticky='nsew')
        self.rowconfigure(r_0, weight=1)
        self.columnconfigure(c_0, weight=25)

        ttk.Label(column__left, text="Left Column").grid(row=0, column=0, sticky='nsew')
        column__left.rowconfigure(0, weight=1)
        column__left.columnconfigure(0, weight=1)
        
        c_0 += 1
        column__right = ttk.Frame(self)
        column__right.grid(row=r_0, column=c_0, sticky='nsew')
        self.columnconfigure(c_0, weight=75)

        ttk.Label(column__right, text="Right Column").grid(row=0, column=0, sticky='nsew')
        column__right.rowconfigure(0, weight=1)
        column__right.columnconfigure(0, weight=1)
        

        return

class EditorTab(ttk.Frame):
    '''Tab for editing site content
    '''

    def __init__(self, parent: ttk.Notebook) -> None:
        super().__init__(parent)

        # Counters for grid layout
        r_0: int = -1
        c_0: int = -1
        r_1: int = -1
        c_1: int = -1
        r_2: int = -1
        c_2: int = -1

        r_0 = 0
        c_0 = 0

        # LEFT COLUMN
        column__left = ttk.Frame(self)
        column__left.grid(row=r_0, column=c_0, sticky='nsew')
        self.rowconfigure(r_0, weight=1)
        self.columnconfigure(c_0, weight=25)

        r_1 = 0
        c_1 = 0
        ttk.Label(column__left, text="Stories").grid(row=r_1, column=c_1, sticky='nsew')
        column__left.rowconfigure(r_1, weight=0)
        column__left.columnconfigure(c_1, weight=0)

        r_1 += 1
        ttk.Label(column__left, text="(list of stories)").grid(row=r_1, column=c_1, sticky='nsew')
        column__left.rowconfigure(r_1, weight=1)
        column__left.columnconfigure(c_1, weight=1)

        r_1 += 1
        ttk.Label(column__left, text="(list of drafts)").grid(row=r_1, column=c_1, sticky='nsew')
        column__left.rowconfigure(r_1, weight=1)
        column__left.columnconfigure(c_1, weight=1)

        # STORY LIST ACTION BUTTONS
        r_1 += 1
        frame__story_list_buttons = ttk.Frame(column__left)
        frame__story_list_buttons.grid(row=r_1, column=c_1, sticky='nsew')
        column__left.rowconfigure(r_1, weight=0)
        column__left.columnconfigure(c_1, weight=0)

        r_2 = 0
        c_2 = 0
        button__add_story = ttk.Button(frame__story_list_buttons, text="Add story")
        button__add_story.grid(row=r_2, column=c_2, sticky='nw')
        frame__story_list_buttons.rowconfigure(r_2, weight=1)
        frame__story_list_buttons.columnconfigure(c_2, weight=1)

        c_2 += 1
        button__remove_story = ttk.Button(frame__story_list_buttons, text="Delete story")
        button__remove_story.grid(row=r_2, column=c_2, sticky='nw')
        frame__story_list_buttons.rowconfigure(r_2, weight=1)
        frame__story_list_buttons.columnconfigure(c_2, weight=1)

        # STORY LIST FILTERS
        r_1 += 1
        frame__story_filters = ttk.Frame(column__left)
        frame__story_filters.grid(row=r_1, column=c_1, sticky='nsew')
        column__left.rowconfigure(r_1, weight=0)
        column__left.columnconfigure(c_1, weight=0)

        r_2 = 0
        c_2 = 0
        ttk.Label(frame__story_filters, text="(filters)").grid(row=r_2, column=c_2, sticky='nsew')
        frame__story_filters.rowconfigure(r_2, weight=1)
        frame__story_filters.columnconfigure(c_2, weight=1)

        # RIGHT COLUMN
        c_0 += 1
        column__right = ttk.Frame(self)
        column__right.grid(row=r_0, column=c_0, sticky='nsew')
        self.columnconfigure(c_0, weight=75)

        r_1 = 0
        c_1 = 0
        ttk.Label(column__right, text="(editing window)").grid(row=r_1, column=c_1, sticky='nsew')
        column__right.rowconfigure(r_1, weight=1)
        column__right.columnconfigure(c_1, weight=1)

        # STORY ACTION BUTTONS
        r_1 += 1
        self.frame__story_buttons = ttk.Frame(column__right)
        self.frame__story_buttons.grid(row=r_1, column=c_1, sticky='nsew')
        column__right.rowconfigure(r_1, weight=0)
        column__right.columnconfigure(c_1, weight=0)

        r_2 = 0
        c_2 = 0
        button__save_draft = ttk.Button(self.frame__story_buttons, text="Save draft")
        button__save_draft.grid(row=r_2, column=c_2, sticky='ne')
        self.frame__story_buttons.rowconfigure(r_2, weight=1)
        self.frame__story_buttons.columnconfigure(c_2, weight=1)

        c_2 += 1
        button__publish_story = ttk.Button(self.frame__story_buttons, text="Publish story")
        button__publish_story.grid(row=r_2, column=c_2, sticky='ne')
        self.frame__story_buttons.rowconfigure(r_2, weight=1)
        self.frame__story_buttons.columnconfigure(c_2, weight=1)

        return