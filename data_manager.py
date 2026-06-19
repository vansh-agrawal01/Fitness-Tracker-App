import json
import os
from tkinter import messagebox

class DataManager:
    def __init__(self):
        self.file_name = "cards_data.json"

    def load_from_file(self):
        if os.path.exists(self.file_name):
            try:
                with open(self.file_name, "r") as f:
                    return json.load(f)
            except:
                pass 
                
        return [
            {"q": "What is Python?", "a": "A high-level programming language."},
            {"q": "What is RAM?", "a": "Random Access Memory."},
            {"q": "What is SQL?", "a": "Structured Query Language."}
        ]

    def save_to_file(self, my_cards):
        try:
            with open(self.file_name, "w") as f:
                json.dump(my_cards, f, indent=4)
        except:
            messagebox.showerror("Error", "File details could not be saved!")
