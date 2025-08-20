import json
import tkinter as tk
from tkinter import messagebox
import random

class QuizApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Quiz Application")
        self.master.geometry("750x550")

        # Load all categories from their respective JSON files
        self.categories = {
            "Science": "science.json",
            "Indian History": "history.json"
            # Agar aur categories add karni hain to yahan add kar sakte ho
        }

        # Start Frame (Category + Number of Questions select)
        self.start_frame = tk.Frame(master)
        self.start_frame.pack(pady=100)

        tk.Label(self.start_frame, text="Select Category:", font=("Arial", 14)).pack(pady=5)
        self.category_var = tk.StringVar()
        self.category_var.set("Science")  # Default category

        self.category_menu = tk.OptionMenu(self.start_frame, self.category_var, *self.categories.keys())
        self.category_menu.config(font=("Arial", 12))
        self.category_menu.pack(pady=5)

        tk.Label(self.start_frame, text="Enter number of questions:", font=("Arial", 14)).pack(pady=5)
        self.num_entry = tk.Entry(self.start_frame, font=("Arial", 14))
        self.num_entry.pack(pady=5)

        self.start_button = tk.Button(self.start_frame, text="Start Quiz", font=("Arial", 14), command=self.start_quiz)
        self.start_button.pack(pady=20)

        # Quiz Frame (hidden initially)
        self.quiz_frame = tk.Frame(master)

        self.question_label = tk.Label(self.quiz_frame, text="", font=("Arial", 16), wraplength=700, justify="left")
        self.question_label.pack(pady=20)

        self.var = tk.StringVar()
        self.options = []
        for i in range(4):
            rb = tk.Radiobutton(self.quiz_frame, text="", variable=self.var, value="", font=("Arial", 14), command=self.check_answer)
            rb.pack(anchor='w', padx=50, pady=5)
            self.options.append(rb)

        self.result_label = tk.Label(self.quiz_frame, text="", font=("Arial", 16, "bold"))
        self.result_label.pack(pady=(20, 5))

        self.explanation_label = tk.Label(self.quiz_frame, text="", font=("Arial", 12), fg="blue", wraplength=700, justify="left")
        self.explanation_label.pack(pady=(0, 20))

        self.next_button = tk.Button(self.quiz_frame, text="Next Question", command=self.next_question, state="disabled")
        self.next_button.pack(pady=10)

        # Quiz variables
        self.questions = []
        self.q_index = 0
        self.score = 0

    def start_quiz(self):
        category = self.category_var.get()
        filename = self.categories[category]

        try:
            with open(filename, "r", encoding="utf-8") as f:
                all_questions = json.load(f)
        except FileNotFoundError:
            messagebox.showerror("Error", f"File {filename} not found.")
            return
        except json.JSONDecodeError:
            messagebox.showerror("Error", f"Error decoding {filename}.")
            return

        try:
            num = int(self.num_entry.get())
            if num < 1 or num > len(all_questions):
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid Input", f"Please enter a number between 1 and {len(all_questions)}")
            return

        self.questions = random.sample(all_questions, num)
        self.score = 0
        self.q_index = 0

        # Hide start frame, show quiz frame
        self.start_frame.pack_forget()
        self.quiz_frame.pack()

        self.load_question()

    def load_question(self):
        self.var.set(None)
        self.explanation_label.config(text="")
        self.result_label.config(text="", fg="black")
        self.next_button.config(state="disabled")

        q = self.questions[self.q_index]
        self.question_label.config(text=f"Q{self.q_index+1}. {q['question']}")

        for i, option in enumerate(q['options']):
            self.options[i].config(text=option, value=option, state="normal")

    def check_answer(self):
        selected = self.var.get()
        correct = self.questions[self.q_index]['answer']
        explanation = self.questions[self.q_index]['explanation']

        if selected == correct:
            self.result_label.config(text="Correct!", fg="green")
            self.score += 1
        else:
            self.result_label.config(text=f"Wrong! Correct answer: {correct}", fg="red")

        for rb in self.options:
            rb.config(state="disabled")

        self.explanation_label.config(text=f"Explanation: {explanation}")
        self.next_button.config(state="normal")

    def next_question(self):
        self.q_index += 1
        if self.q_index == len(self.questions):
            messagebox.showinfo("Quiz Completed", f"Your score is {self.score} out of {len(self.questions)}.")
            self.master.destroy()
        else:
            self.load_question()

def main():
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()