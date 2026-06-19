import tkinter as tk
from tkinter import messagebox
from data_manager import DataManager

class FlashcardProject:
    def __init__(self, window):
        self.window = window
        self.window.title("My Flashcard Application")
        self.window.geometry("500x550")
        
        # --- DARK THEME COLORS ---
        self.bg_dark = "#1e1e1e"       
        self.bg_card = "#2d2d2d"       
        self.text_light = "#ffffff"    
        self.text_blue = "#64b5f6"     
        self.text_green = "#81c784"    
        self.bg_input = "#333333"      
        
        self.window.configure(bg=self.bg_dark)
        
        self.index = 0
        self.quiz_started = False 
        
        self.db = DataManager()
        self.my_cards = self.db.load_from_file()
        
        self.create_layouts()
        self.reset_to_empty_screen()

    def create_layouts(self):
        self.number_lbl = tk.Label(self.window, text="", font=("Arial", 11), bg=self.bg_dark, fg=self.text_light)
        self.number_lbl.pack(pady=5)

        self.main_box = tk.Frame(self.window, bg=self.bg_card, borderwidth=1, relief="solid", highlightbackground="#444444")
        self.main_box.pack(fill="both", expand=True, padx=20, pady=10)

        self.heading_lbl = tk.Label(self.main_box, text="", font=("Arial", 10, "bold"), fg=self.text_blue, bg=self.bg_card)
        self.heading_lbl.pack(pady=10)

        self.text_lbl = tk.Label(self.main_box, text="", font=("Arial", 14), bg=self.bg_card, fg=self.text_light, wraplength=380)
        self.text_lbl.pack(fill="both", expand=True, pady=10)

        self.btn_group = tk.Frame(self.window, bg=self.bg_dark)
        self.btn_group.pack(fill="x", padx=20, pady=5)

        tk.Button(self.btn_group, text="◀ Previous", command=self.click_prev, bg="#424242", fg=self.text_light, activebackground="#555555", activeforeground=self.text_light).pack(side="left")
        
        self.flip_btn = tk.Button(self.btn_group, text="Start Quiz", command=self.start_quiz, bg="#2e7d32", fg=self.text_light, activebackground="#388e3c", activeforeground=self.text_light)
        self.flip_btn.pack(side="left", fill="x", expand=True, padx=10)
        
        tk.Button(self.btn_group, text="Next ▶", command=self.click_next, bg="#424242", fg=self.text_light, activebackground="#555555", activeforeground=self.text_light).pack(side="right")

        self.input_group = tk.LabelFrame(self.window, text=" Can you enter your question and answer: ", bg=self.bg_dark, fg=self.text_light)
        self.input_group.pack(fill="x", padx=20, pady=10)

        tk.Label(self.input_group, text="Question:", bg=self.bg_dark, fg=self.text_light).grid(row=0, column=0, padx=5, pady=5)
        self.box_q = tk.Entry(self.input_group, width=42, bg=self.bg_input, fg=self.text_light, insertbackground="white")
        self.box_q.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.input_group, text="Answer:", bg=self.bg_dark, fg=self.text_light).grid(row=1, column=0, padx=5, pady=5)
        self.box_a = tk.Entry(self.input_group, width=42, bg=self.bg_input, fg=self.text_light, insertbackground="white")
        self.box_a.grid(row=1, column=1, padx=5, pady=5)

        self.action_group1 = tk.Frame(self.input_group, bg=self.bg_dark)
        self.action_group1.grid(row=2, column=0, columnspan=2, pady=5)

        tk.Button(self.action_group1, text="Save New", command=self.click_add, bg="#1565c0", fg=self.text_light).pack(side="left", padx=5)
        tk.Button(self.action_group1, text="Update Current", command=self.click_update, bg="#ef6c00", fg=self.text_light).pack(side="left", padx=5)
        tk.Button(self.action_group1, text="Delete This", command=self.click_delete, bg="#c62828", fg=self.text_light).pack(side="left", padx=5)

    def reset_to_empty_screen(self):
        self.quiz_started = False
        self.number_lbl.config(text="Welcome to Flashcard Quiz!")
        self.heading_lbl.config(text="READY TO TEST?", fg=self.text_blue)
        self.text_lbl.config(text="Press the 'Start Quiz' button below to display your first question.")
        self.flip_btn.config(text="Start Quiz", command=self.start_quiz, bg="#2e7d32")
        
        self.box_q.delete(0, tk.END)
        self.box_a.delete(0, tk.END)

    def start_quiz(self):
        if len(self.my_cards) == 0:
            messagebox.showwarning("Empty", "No cards found! Please add a card below first.")
            return
        self.quiz_started = True
        self.show_card()

    def show_card(self):
        if not self.quiz_started:
            return
        total = len(self.my_cards)
        if total == 0:
            self.reset_to_empty_screen()
            return
        if self.index >= total:
            self.index = total - 1
        self.number_lbl.config(text=f"Card Number: {self.index + 1} of {total}")
        self.click_question()

    def click_question(self):
        if not self.quiz_started:
            return
        self.heading_lbl.config(text="QUESTION", fg=self.text_blue)
        self.text_lbl.config(text=self.my_cards[self.index]["q"])
        self.flip_btn.config(text="See Answer", command=self.click_answer, bg="#2e7d32")
        self.box_q.delete(0, tk.END)
        self.box_a.delete(0, tk.END)

    def click_answer(self):
        if not self.quiz_started:
            return
        self.heading_lbl.config(text="ANSWER", fg=self.text_green)
        self.text_lbl.config(text=self.my_cards[self.index]["a"])
        self.flip_btn.config(text="Back to Question", command=self.click_question, bg="#424242")

    def click_next(self):
        if not self.quiz_started:
            messagebox.showinfo("Info", "Please click 'Start Quiz' first!")
            return
        if len(self.my_cards) > 0:
            self.index = (self.index + 1) % len(self.my_cards)
            self.show_card()

    def click_prev(self):
        if not self.quiz_started:
            messagebox.showinfo("Info", "Please click 'Start Quiz' first!")
            return
        if len(self.my_cards) > 0:
            self.index = (self.index - 1) % len(self.my_cards)
            self.show_card()

    def click_add(self):
        question_text = self.box_q.get().strip()
        answer_text = self.box_a.get().strip()
        if question_text == "" or answer_text == "":
            messagebox.showwarning("Blank Entry", "Please fill both text boxes first!")
            return
        self.my_cards.append({"q": question_text, "a": answer_text})
        self.db.save_to_file(self.my_cards)
        self.box_q.delete(0, tk.END)
        self.box_a.delete(0, tk.END)
        self.quiz_started = True
        self.index = len(self.my_cards) - 1
        self.show_card()
        messagebox.showinfo("Success", "Card added successfully!")

    def click_update(self):
        if not self.quiz_started or len(self.my_cards) == 0:
            return
        question_text = self.box_q.get().strip()
        answer_text = self.box_a.get().strip()
        if question_text == "" or answer_text == "":
            messagebox.showwarning("Blank Entry", "Please fill both text boxes to update!")
            return
        self.my_cards[self.index]["q"] = question_text
        self.my_cards[self.index]["a"] = answer_text
        self.db.save_to_file(self.my_cards)
        self.box_q.delete(0, tk.END)
        self.box_a.delete(0, tk.END)
        self.show_card()
        messagebox.showinfo("Success", "Card updated successfully!")

    def click_delete(self):
        if not self.quiz_started or len(self.my_cards) == 0:
            return
        ask = messagebox.askyesno("Delete", "Are you sure you want to delete this card?")
        if ask:
            self.my_cards.pop(self.index)
            self.db.save_to_file(self.my_cards)
            if self.index >= len(self.my_cards) and self.index > 0:
                self.index -= 1
            self.show_card()
