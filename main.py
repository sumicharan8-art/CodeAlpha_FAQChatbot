
import tkinter as tk
from tkinter import font as tkfont
import threading

from matcher import FAQMatcher


class CrakkerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Crakker - FAQ Chatbot | CodeAlpha")
        self.root.geometry("650x600")
        self.root.minsize(500, 450)
        self.root.configure(bg="#e9edf2")

        self.matcher = None  # loaded in background so UI opens instantly
        self._build_ui()
        threading.Thread(target=self._load_matcher, daemon=True).start()

    def _build_ui(self):
        header = tk.Frame(self.root, bg="#2b2d42", height=60)
        header.pack(fill="x")
        header.pack_propagate(False)
        tk.Label(
            header,
            text="🤖 Crakker",
            font=("Segoe UI", 16, "bold"),
            bg="#2b2d42",
            fg="white",
        ).pack(side="left", padx=15, pady=10)
        self.status_label = tk.Label(
            header, text="Loading...", font=("Segoe UI", 9), bg="#2b2d42", fg="#8d99ae"
        )
        self.status_label.pack(side="right", padx=15)

        # Chat history area
        chat_frame = tk.Frame(self.root, bg="#e9edf2")
        chat_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.chat_canvas = tk.Text(
            chat_frame,
            wrap="word",
            state="disabled",
            font=("Segoe UI", 11),
            bg="white",
            relief="flat",
            padx=10,
            pady=10,
        )
        scrollbar = tk.Scrollbar(chat_frame, command=self.chat_canvas.yview)
        self.chat_canvas.configure(yscrollcommand=scrollbar.set)
        self.chat_canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        bold_font = tkfont.Font(self.chat_canvas, self.chat_canvas.cget("font"))
        bold_font.configure(weight="bold")
        self.chat_canvas.tag_configure("user_tag", foreground="#4361ee", font=bold_font)
        self.chat_canvas.tag_configure("bot_tag", foreground="#2b2d42", font=bold_font)
        self.chat_canvas.tag_configure("user_msg", foreground="#1a1a2e")
        self.chat_canvas.tag_configure("bot_msg", foreground="#333333")

        # Input row
        input_frame = tk.Frame(self.root, bg="#e9edf2")
        input_frame.pack(fill="x", padx=10, pady=(0, 10))

        self.entry = tk.Entry(input_frame, font=("Segoe UI", 12), relief="flat")
        self.entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 8))
        self.entry.bind("<Return>", lambda event: self.send_message())
        self.entry.focus_set()

        self.send_btn = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            bg="#4361ee",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            relief="flat",
            padx=18,
            cursor="hand2",
        )
        self.send_btn.pack(side="right")

    def _load_matcher(self):
        self.matcher = FAQMatcher()
        self.root.after(0, self._on_ready)

    def _on_ready(self):
        self.status_label.config(text="Online")
        self._append_message(
            "Crakker",
            "Hi! I'm Crakker 🤖 — ask me general questions, tech basics, or just say hello!",
            "bot",
        )

    def send_message(self):
        text = self.entry.get().strip()
        if not text or self.matcher is None:
            return
        self.entry.delete(0, "end")
        self._append_message("You", text, "user")

        self.send_btn.config(state="disabled")
        threading.Thread(target=self._respond, args=(text,), daemon=True).start()

    def _respond(self, text):
        answer = self.matcher.get_response(text)
        self.root.after(0, self._append_message, "Crakker", answer, "bot")
        self.root.after(0, lambda: self.send_btn.config(state="normal"))

    def _append_message(self, sender, message, kind):
        self.chat_canvas.config(state="normal")
        tag_name = "user_tag" if kind == "user" else "bot_tag"
        msg_tag = "user_msg" if kind == "user" else "bot_msg"
        self.chat_canvas.insert("end", f"{sender}: ", tag_name)
        self.chat_canvas.insert("end", f"{message}\n\n", msg_tag)
        self.chat_canvas.config(state="disabled")
        self.chat_canvas.see("end")


def main():
    root = tk.Tk()
    app = CrakkerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()