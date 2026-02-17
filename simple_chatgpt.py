import tkinter as tk
from tkinter import ttk
class SimpleChatbot:
    def __init__(self, root):
        self.root = root
        self.root.title("Chatbot")
        self.root.geometry("520x650")
        self.root.configure(bg="#0f2027")
        self.responses = {
            "hello": "Hii",
            "how are you": "I'm fine, thanks!",
            "bye": "Goodbye! Have a great day!"
        }
        title = tk.Label(
            root,
            text="SIMPLE CHATBOT",
            font=("Helvetica", 18, "bold"),
            bg="#373938",
            fg="#00f2fe"
        )
        title.pack(pady=15)
        self.chat_frame = tk.Frame(root, bg="#203a43")
        self.chat_frame.pack(padx=15, pady=10, fill=tk.BOTH, expand=True)
        self.canvas = tk.Canvas(self.chat_frame, bg="#203a43", highlightthickness=0)
        self.scrollbar = ttk.Scrollbar(self.chat_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg="#203a43")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")
        self.entry = tk.Entry(
            root,
            font=("Helvetica", 12),
            bg="white"
        )
        self.entry.pack(padx=15, pady=8, fill=tk.X)
        self.entry.bind("<Return>", self.send_message)
        send_btn = tk.Button(
            root,
            text="Send",
            font=("Helvetica", 12, "bold"),
            bg="#00c6ff",
            fg="black",
            activebackground="#0072ff",
            command=self.send_message
        )
        send_btn.pack(pady=10)
    def get_response(self, user_input):
        return self.responses.get(
            user_input.lower().strip(),
            "Sorry, I don't understand that. 🤔"
        )

    def add_message(self, message, sender):
        if sender == "user":
            bg_color = "#00c6ff"
            anchor = "e"
        else:
            bg_color = "#4CAF50"
            anchor = "w"
        msg_label = tk.Label(
            self.scrollable_frame,
            text=message,
            bg=bg_color,
            fg="black",
            font=("Helvetica", 11),
            wraplength=350,
            justify="left",
            padx=10,
            pady=6
        )
        msg_label.pack(anchor=anchor, pady=5, padx=10)

        self.canvas.update_idletasks()
        self.canvas.yview_moveto(1.0)

    def send_message(self, event=None):
        user_text = self.entry.get().strip()
        if not user_text:
            return

        self.add_message(f"You: {user_text}", "user")

        response = self.get_response(user_text)
        self.add_message(f"Bot: {response}", "bot")

        self.entry.delete(0, tk.END)

        if user_text.lower() == "bye":
            self.root.after(1500, self.root.quit)
if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleChatbot(root)
    root.mainloop()
