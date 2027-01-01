import locale
import os
import subprocess as sp
import webbrowser
from tkinter import messagebox

import psutil
from application.helpers import constants
from application.config.settings import Settings

chrome_path = Settings.CHROME_PATH
webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(chrome_path))

edge_path = Settings.EDGE_PATH
webbrowser.register('edge', None, webbrowser.BackgroundBrowser(edge_path))

# Get local language code for wikipedia articles
lang_code = locale.getdefaultlocale()[0].split('_')[0]


def event_handler_callback(event: str=None, query: str=None):

    if event == "start_app":
        os.system(query)
        return None

    elif event == "execute_subprocess":
        response = sp.getoutput(query)
        return response

    elif event == "open_url":
        webbrowser.get('edge').open(query)
        return None

    elif event == "search_query":
        url = "https://duckduckgo.com/?q={}".format(query.strip())
        webbrowser.get('edge').open(url)
        return None

def about_dialog_callback():
    messagebox.showinfo('About', constants.ABOUT)

def destroy_root_callback(root):
    if messagebox.askokcancel("Quit", "Do you want to quit?"):
        root.destroy()
