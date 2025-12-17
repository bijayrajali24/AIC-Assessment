import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from owlready2 import *
import random
from datetime import datetime

class PercentageITS:
    def __init__(self, root):
        self.root = root
        self.root.title("Intelligent Tutoring System - Percentage Problems")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")
        
        # Load ontology
        self.onto = None
        self.load_ontology()
        
        # Student data
        self.student_name = ""
        self.student_level = "Beginner"
        self.current_problem = None
        self.score = 0
        self.problems_attempted = 0
        
        # Create UI
        self.create_widgets()
        
    def load_ontology(self):
        """Load the OWL ontology file"""
        self.onto = get_ontology("file://PercentageITS.owl").load()
        print("Ontology loaded successfully!")
 
 
    def create_widgets(self):
        """Create the main UI components"""
        # Header
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, 
                              text="📚 Percentage Problems Tutor",
                              font=("Arial", 24, "bold"),
                              bg="#2c3e50", fg="white")
        title_label.pack(pady=20)
        
        # Main container
        main_container = tk.Frame(self.root, bg="#f0f0f0")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left panel - Student info and controls
        left_panel = tk.Frame(main_container, bg="white", relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10))
        
        # Student Information Section
        info_label = tk.Label(left_panel, text="Student Information",
                            font=("Arial", 14, "bold"), bg="white")
        info_label.pack(pady=10, padx=10)
        
        # Name input
        tk.Label(left_panel, text="Name:", bg="white", font=("Arial", 11)).pack(pady=5)
        self.name_entry = tk.Entry(left_panel, font=("Arial", 11), width=20)
        self.name_entry.pack(pady=5)
        
        # Level selection
        tk.Label(left_panel, text="Difficulty Level:", bg="white", font=("Arial", 11)).pack(pady=5)
        self.level_var = tk.StringVar(value="Beginner")
        levels = ["Beginner", "Intermediate", "Advanced"]
        self.level_combo = ttk.Combobox(left_panel, textvariable=self.level_var,
                                       values=levels, state="readonly", width=18)
        self.level_combo.pack(pady=5)
        
        # Start button
        start_btn = tk.Button(left_panel, text="Start Learning",
                            command=self.start_session,
                            bg="#27ae60", fg="white",
                            font=("Arial", 12, "bold"),
                            cursor="hand2", relief=tk.RAISED, bd=3)
        start_btn.pack(pady=20, padx=10, fill=tk.X)
        
        # Score display
        self.score_label = tk.Label(left_panel, text="Score: 0/0",
                                   font=("Arial", 12, "bold"), bg="white")
        self.score_label.pack(pady=10)
        
        # Problem type buttons
        tk.Label(left_panel, text="Select Problem Type:",
                bg="white", font=("Arial", 11, "bold")).pack(pady=10)
        
        discount_btn = tk.Button(left_panel, text="Discount Problem",
                               command=lambda: self.generate_problem("discount"),
                               bg="#3498db", fg="white", font=("Arial", 10))
        discount_btn.pack(pady=5, padx=10, fill=tk.X)
        
        increase_btn = tk.Button(left_panel, text="Increase Problem",
                               command=lambda: self.generate_problem("increase"),
                               bg="#9b59b6", fg="white", font=("Arial", 10))
        increase_btn.pack(pady=5, padx=10, fill=tk.X)
        
        reverse_btn = tk.Button(left_panel, text="Reverse Problem",
                              command=lambda: self.generate_problem("reverse"),
                              bg="#e67e22", fg="white", font=("Arial", 10))
        reverse_btn.pack(pady=5, padx=10, fill=tk.X)
        
        # Tutorial button
        tutorial_btn = tk.Button(left_panel, text="📖 View Tutorial",
                               command=self.show_tutorial,
                               bg="#16a085", fg="white", font=("Arial", 10))
        tutorial_btn.pack(pady=20, padx=10, fill=tk.X)
        
        # Right panel - Problem and solution area
        right_panel = tk.Frame(main_container, bg="white", relief=tk.RAISED, bd=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Problem display
        problem_frame = tk.LabelFrame(right_panel, text="Current Problem",
                                     font=("Arial", 12, "bold"),
                                     bg="white", fg="#2c3e50")
        problem_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.problem_text = scrolledtext.ScrolledText(problem_frame,
                                                     wrap=tk.WORD,
                                                     font=("Arial", 12),
                                                     height=8,
                                                     bg="#ecf0f1")
        self.problem_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Solution input
        solution_frame = tk.Frame(right_panel, bg="white")
        solution_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(solution_frame, text="Your Answer:",
                font=("Arial", 12, "bold"), bg="white").pack(side=tk.LEFT, padx=5)
        
        self.answer_entry = tk.Entry(solution_frame, font=("Arial", 12), width=15)
        self.answer_entry.pack(side=tk.LEFT, padx=5)
        self.answer_entry.bind('<Return>', lambda e: self.check_answer())
        
        submit_btn = tk.Button(solution_frame, text="Submit Answer",
                             command=self.check_answer,
                             bg="#27ae60", fg="white",
                             font=("Arial", 11, "bold"),
                             cursor="hand2")
        submit_btn.pack(side=tk.LEFT, padx=5)
        
        hint_btn = tk.Button(solution_frame, text="💡 Hint",
                           command=self.show_hint,
                           bg="#f39c12", fg="white",
                           font=("Arial", 11),
                           cursor="hand2")
        hint_btn.pack(side=tk.LEFT, padx=5)
        
        # Steps display
        steps_frame = tk.LabelFrame(right_panel, text="Solution Steps",
                                   font=("Arial", 12, "bold"),
                                   bg="white", fg="#2c3e50")
        steps_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.steps_text = scrolledtext.ScrolledText(steps_frame,
                                                   wrap=tk.WORD,
                                                   font=("Arial", 11),
                                                   height=8,
                                                   bg="#ecf0f1",
                                                   state=tk.DISABLED)
        self.steps_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Feedback area
        self.feedback_label = tk.Label(right_panel, text="",
                                      font=("Arial", 11),
                                      bg="white", fg="#27ae60",
                                      wraplength=500)
        self.feedback_label.pack(pady=10)
    
    def start_session(self):
        """Initialize learning session"""
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("Input Required", "Please enter your name!")
            return
        
        self.student_name = name
        self.student_level = self.level_var.get()
        self.score = 0
        self.problems_attempted = 0
        
        welcome_msg = f"Welcome, {self.student_name}!\n\n"
        welcome_msg += f"Difficulty Level: {self.student_level}\n\n"
        welcome_msg += "Select a problem type from the left panel to begin.\n\n"
        welcome_msg += "Good luck with your learning! 🎓"
        
        self.problem_text.delete(1.0, tk.END)
        self.problem_text.insert(1.0, welcome_msg)
        self.update_score_display()
        
    def generate_problem(self, problem_type):
        """Generate a new problem based on type"""
        if not self.student_name:
            messagebox.showwarning("Start Session", "Please start a session first!")
            return
        
        self.answer_entry.delete(0, tk.END)
        self.steps_text.config(state=tk.NORMAL)
        self.steps_text.delete(1.0, tk.END)
        self.steps_text.config(state=tk.DISABLED)
        self.feedback_label.config(text="")
        
        # Generate problem based on difficulty
        if self.student_level == "Beginner":
            original = random.randint(20, 100)
            percentage = random.choice([10, 20, 25, 30, 50])
        elif self.student_level == "Intermediate":
            original = random.randint(50, 500)
            percentage = random.randint(5, 75)
        else:  # Advanced
            original = random.randint(100, 1000)
            percentage = random.randint(1, 99)
        
        if problem_type == "discount":
            change = original * (percentage / 100)
            answer = original - change
            problem_text = f"💰 Discount Problem\n\n"
            problem_text += f"A product originally costs ${original}.\n"
            problem_text += f"There is a {percentage}% discount.\n\n"
            problem_text += f"What is the final price after the discount?\n\n"
            problem_text += f"Round your answer to 2 decimal places."
            
            self.current_problem = {
                'type': 'discount',
                'original': original,
                'percentage': percentage,
                'answer': round(answer, 2)
            }
            
        elif problem_type == "increase":
            change = original * (percentage / 100)
            answer = original + change
            problem_text = f"📈 Increase Problem\n\n"
            problem_text += f"A product originally costs ${original}.\n"
            problem_text += f"The price increases by {percentage}%.\n\n"
            problem_text += f"What is the new price after the increase?\n\n"
            problem_text += f"Round your answer to 2 decimal places."
            
            self.current_problem = {
                'type': 'increase',
                'original': original,
                'percentage': percentage,
                'answer': round(answer, 2)
            }
            
        else:  # reverse
            final = random.randint(50, 500)
            percentage = random.choice([10, 20, 25, 30, 50])
            # After discount: final = original * (1 - percentage/100)
            original = final / (1 - percentage/100)
            problem_text = f"🔄 Reverse Problem\n\n"
            problem_text += f"After a {percentage}% discount, a product costs ${final}.\n\n"
            problem_text += f"What was the original price before the discount?\n\n"
            problem_text += f"Round your answer to 2 decimal places."
            
            self.current_problem = {
                'type': 'reverse',
                'original': round(original, 2),
                'percentage': percentage,
                'final': final,
                'answer': round(original, 2)
            }
        
        self.problem_text.delete(1.0, tk.END)
        self.problem_text.insert(1.0, problem_text)
    
    def check_answer(self):
        """Check student's answer"""
        if not self.current_problem:
            messagebox.showwarning("No Problem", "Please generate a problem first!")
            return
        
        try:
            student_answer = float(self.answer_entry.get())
            correct_answer = self.current_problem['answer']
            
            self.problems_attempted += 1
            
            # Check if answer is correct (within 0.01 tolerance)
            if abs(student_answer - correct_answer) < 0.01:
                self.score += 1
                self.feedback_label.config(
                    text=f"✅ Correct! Well done, {self.student_name}!",
                    fg="#27ae60"
                )
                self.show_solution(correct=True)
            else:
                self.feedback_label.config(
                    text=f"❌ Not quite. The correct answer is ${correct_answer}",
                    fg="#e74c3c"
                )
                self.show_solution(correct=False)
            
            self.update_score_display()
            
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number!")
    
    def show_solution(self, correct):
        """Display step-by-step solution"""
        self.steps_text.config(state=tk.NORMAL)
        self.steps_text.delete(1.0, tk.END)
        
        problem = self.current_problem
        steps = "Step-by-Step Solution:\n" + "="*50 + "\n\n"
        
        if problem['type'] == 'discount':
            steps += f"Step 1: Identify the values\n"
            steps += f"   • Original price = ${problem['original']}\n"
            steps += f"   • Discount percentage = {problem['percentage']}%\n\n"
            
            steps += f"Step 2: Convert percentage to decimal\n"
            steps += f"   • {problem['percentage']}% = {problem['percentage']}/100 = {problem['percentage']/100}\n\n"
            
            steps += f"Step 3: Calculate discount amount\n"
            discount_amount = problem['original'] * (problem['percentage']/100)
            steps += f"   • Discount = ${problem['original']} × {problem['percentage']/100} = ${discount_amount:.2f}\n\n"
            
            steps += f"Step 4: Subtract discount from original price\n"
            steps += f"   • Final price = ${problem['original']} - ${discount_amount:.2f} = ${problem['answer']}\n\n"
            
        elif problem['type'] == 'increase':
            steps += f"Step 1: Identify the values\n"
            steps += f"   • Original price = ${problem['original']}\n"
            steps += f"   • Increase percentage = {problem['percentage']}%\n\n"
            
            steps += f"Step 2: Convert percentage to decimal\n"
            steps += f"   • {problem['percentage']}% = {problem['percentage']}/100 = {problem['percentage']/100}\n\n"
            
            steps += f"Step 3: Calculate increase amount\n"
            increase_amount = problem['original'] * (problem['percentage']/100)
            steps += f"   • Increase = ${problem['original']} × {problem['percentage']/100} = ${increase_amount:.2f}\n\n"
            
            steps += f"Step 4: Add increase to original price\n"
            steps += f"   • Final price = ${problem['original']} + ${increase_amount:.2f} = ${problem['answer']}\n\n"
            
        else:  # reverse
            steps += f"Step 1: Identify the values\n"
            steps += f"   • Final price (after discount) = ${problem['final']}\n"
            steps += f"   • Discount percentage = {problem['percentage']}%\n\n"
            
            steps += f"Step 2: Understand the relationship\n"
            steps += f"   • After {problem['percentage']}% discount, we have {100-problem['percentage']}% left\n"
            steps += f"   • Final price = Original price × {(100-problem['percentage'])/100}\n\n"
            
            steps += f"Step 3: Rearrange to find original price\n"
            steps += f"   • Original price = Final price ÷ {(100-problem['percentage'])/100}\n\n"
            
            steps += f"Step 4: Calculate\n"
            steps += f"   • Original price = ${problem['final']} ÷ {(100-problem['percentage'])/100} = ${problem['answer']}\n\n"
        
        if correct:
            steps += "\n✨ Excellent work! You've mastered this concept!"
        else:
            steps += "\n💪 Keep practicing! Review the steps above and try another problem."
        
        self.steps_text.insert(1.0, steps)
        self.steps_text.config(state=tk.DISABLED)
    
    def show_hint(self):
        """Show a hint for the current problem"""
        if not self.current_problem:
            messagebox.showinfo("No Problem", "Please generate a problem first!")
            return
        
        problem = self.current_problem
        hint = "💡 Hint:\n\n"
        
        if problem['type'] == 'discount':
            hint += f"1. First, find {problem['percentage']}% of ${problem['original']}\n"
            hint += f"2. Then subtract this amount from ${problem['original']}\n"
            hint += f"3. Formula: Final Price = Original × (1 - Percentage/100)"
            
        elif problem['type'] == 'increase':
            hint += f"1. First, find {problem['percentage']}% of ${problem['original']}\n"
            hint += f"2. Then add this amount to ${problem['original']}\n"
            hint += f"3. Formula: Final Price = Original × (1 + Percentage/100)"
            
        else:  # reverse
            hint += f"1. After {problem['percentage']}% discount, you have {100-problem['percentage']}% remaining\n"
            hint += f"2. Divide the final price by this decimal value\n"
            hint += f"3. Formula: Original = Final ÷ (1 - Percentage/100)"
        
        messagebox.showinfo("Hint", hint)
    
    def show_tutorial(self):
        """Show tutorial window"""
        tutorial_window = tk.Toplevel(self.root)
        tutorial_window.title("Percentage Problems Tutorial")
        tutorial_window.geometry("700x600")
        tutorial_window.configure(bg="white")
        
        # Title
        title = tk.Label(tutorial_window, text="📚 Percentage Problems Tutorial",
                        font=("Arial", 18, "bold"), bg="white", fg="#2c3e50")
        title.pack(pady=20)
        
        # Tutorial content
        tutorial_text = scrolledtext.ScrolledText(tutorial_window,
                                                 wrap=tk.WORD,
                                                 font=("Arial", 11),
                                                 bg="#ecf0f1")
        tutorial_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        content = """
UNDERSTANDING PERCENTAGES
========================================

What is a Percentage?
A percentage is a way of expressing a number as a fraction of 100.
The symbol % means "per hundred" or "out of 100".

Example: 25% means 25 out of 100, or 25/100, or 0.25


DISCOUNT PROBLEMS
========================================

When an item has a discount, you pay LESS than the original price.

Formula: Final Price = Original Price - (Original Price × Discount%)

Example:
A shirt costs $80 with a 25% discount.
Step 1: Calculate discount amount = $80 × 0.25 = $20
Step 2: Subtract from original = $80 - $20 = $60
Final price = $60


INCREASE PROBLEMS
========================================

When a price increases, you pay MORE than the original price.

Formula: New Price = Original Price + (Original Price × Increase%)

Example:
A product costs $50 and increases by 30%.
Step 1: Calculate increase amount = $50 × 0.30 = $15
Step 2: Add to original = $50 + $15 = $65
New price = $65


REVERSE PERCENTAGE PROBLEMS
========================================

Finding the original price when you know the final price after a discount.

Formula: Original Price = Final Price ÷ (1 - Discount%/100)

Example:
After a 20% discount, an item costs $64. Find original price.
Step 1: 20% discount means 80% remains (100% - 20% = 80%)
Step 2: Original = $64 ÷ 0.80 = $80
Original price = $80


QUICK TIPS
========================================

✓ Always convert percentages to decimals by dividing by 100
✓ Discount = subtract | Increase = add
✓ Check if your answer makes sense (discount should give lower price)
✓ Round to 2 decimal places for money
✓ Practice regularly to improve!


COMMON MISTAKES TO AVOID
========================================

✗ Forgetting to convert percentage to decimal
✗ Adding instead of subtracting for discounts
✗ Not using the correct formula for reverse problems
✗ Rounding too early in calculations
        """
        
        tutorial_text.insert(1.0, content)
        tutorial_text.config(state=tk.DISABLED)
        
        close_btn = tk.Button(tutorial_window, text="Close",
                            command=tutorial_window.destroy,
                            bg="#3498db", fg="white",
                            font=("Arial", 12))
        close_btn.pack(pady=10)
    
    def update_score_display(self):
        """Update score label"""
        percentage = (self.score / self.problems_attempted * 100) if self.problems_attempted > 0 else 0
        self.score_label.config(
            text=f"Score: {self.score}/{self.problems_attempted} ({percentage:.1f}%)"
        )


def main():
    root = tk.Tk()
    app = PercentageITS(root)
    root.mainloop()


if __name__ == "__main__":
    main()