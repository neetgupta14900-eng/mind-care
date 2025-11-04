import tkinter as tk
from tkinter import messagebox
import pygame  # for audio

# ------------------ COLORS & FONTS ------------------ #
BG_COLOR = "#f5e6e8"         # pastel beige-pink background
BUTTON_COLOR = "#f8d7da"     # soft pink button color
TEXT_COLOR = "#5a4b4b"       # gentle brown text
FONT_TITLE = ("Georgia", 18, "bold")
FONT_MAIN = ("Georgia", 14)

# ------------------ MAIN APP CLASS ------------------ #
class MindCareApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MindCare")
        self.root.geometry("500x600")
        self.root.config(bg=BG_COLOR)
        pygame.mixer.init()

        self.show_login()

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ------------------ LOGIN PAGE ------------------ #
    def show_login(self):
        self.clear()
        tk.Label(self.root, text="Welcome to MindCare 💗", bg=BG_COLOR,
                 fg=TEXT_COLOR, font=FONT_TITLE).pack(pady=40)

        tk.Button(self.root, text="Login", command=self.show_survey,
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=15).pack(pady=20)
        tk.Button(self.root, text="Sign Up", command=self.show_survey,
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=15).pack(pady=20)
        tk.Button(self.root, text="Skip →", command=self.show_home,
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=10).pack(pady=40)

    # ------------------ SURVEY PAGE ------------------ #
    def show_survey(self):
        self.clear()
        tk.Label(self.root, text="🧠 Mental Health Survey", bg=BG_COLOR,
                 fg=TEXT_COLOR, font=FONT_TITLE).pack(pady=20)

        tk.Label(self.root, text="How stressed have you been recently? (1-10)",
                 bg=BG_COLOR, fg=TEXT_COLOR, font=FONT_MAIN).pack(pady=10)
        self.entry = tk.Entry(self.root, font=FONT_MAIN, width=10, justify="center")
        self.entry.pack(pady=10)

        tk.Button(self.root, text="Submit", command=self.submit_survey,
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=12).pack(pady=30)
        tk.Button(self.root, text="Skip →", command=self.show_home,
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=10).pack(pady=10)

    def submit_survey(self):
        stress = self.entry.get()
        if not stress.isdigit() or not (1 <= int(stress) <= 10):
            messagebox.showwarning("MindCare", "Please enter a number between 1 and 10")
            return

        level = int(stress)
        if level <= 3:
            msg = "You seem relaxed! Keep it up 💖"
        elif level <= 6:
            msg = "You’re doing okay — remember to take breaks 🌿"
        else:
            msg = "You’re quite stressed — let’s unwind 🌸"

        messagebox.showinfo("MindCare Result", msg)
        self.show_home()

    # ------------------ HOME PAGE ------------------ #
    def show_home(self):
        self.clear()
        tk.Label(self.root, text="What would you like to do today?", bg=BG_COLOR,
                 fg=TEXT_COLOR, font=FONT_TITLE).pack(pady=40)

        tk.Button(self.root, text="🫁 Breathing Exercise", command=self.show_breathing,
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=20).pack(pady=15)

        tk.Button(self.root, text="🧘 Meditation", command=self.show_meditation,
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=20).pack(pady=15)

        tk.Button(self.root, text="🎵 Music", command=self.show_music,
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=20).pack(pady=15)

        tk.Button(self.root, text="↩ Back", command=self.show_login,
                  font=("Georgia", 14), bg=BUTTON_COLOR, relief="flat", width=10).pack(pady=40)

    # ------------------ BREATHING PAGE ------------------ #
    def show_breathing(self):
        self.clear()
        tk.Label(self.root, text="Breathing Exercise 🫁", bg=BG_COLOR,
                 fg=TEXT_COLOR, font=FONT_TITLE).pack(pady=40)

        tk.Label(self.root, text="Inhale... Hold... Exhale...", bg=BG_COLOR,
                 fg=TEXT_COLOR, font=FONT_MAIN).pack(pady=20)

        tk.Button(self.root, text="Done ✓", command=self.show_home,
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=12).pack(pady=50)

    # ------------------ MEDITATION PAGE ------------------ #
    def show_meditation(self):
        self.clear()
        tk.Label(self.root, text="Meditation Exercise 🧘", bg=BG_COLOR,
                 fg=TEXT_COLOR, font=FONT_TITLE).pack(pady=40)

        tk.Button(self.root, text="Podcast 1", command=lambda: self.play_audio("med1.mp3"),
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=20).pack(pady=10)
        tk.Button(self.root, text="Podcast 2", command=lambda: self.play_audio("med2.mp3"),
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=20).pack(pady=10)
        tk.Button(self.root, text="Podcast 3", command=lambda: self.play_audio("med3.mp3"),
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=20).pack(pady=10)

        tk.Button(self.root, text="Stop Audio", command=lambda: pygame.mixer.music.stop(),
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=12).pack(pady=20)
        tk.Button(self.root, text="↩ Back", command=self.show_home,
                  font=("Georgia", 14), bg=BUTTON_COLOR, relief="flat", width=10).pack(pady=10)

    # ------------------ MUSIC PAGE ------------------ #
    def show_music(self):
        self.clear()
        tk.Label(self.root, text="Music 🎵", bg=BG_COLOR,
                 fg=TEXT_COLOR, font=FONT_TITLE).pack(pady=40)

        tk.Button(self.root, text="Exercise 1", command=lambda: self.play_audio("music1.mp3"),
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=20).pack(pady=10)
        tk.Button(self.root, text="Exercise 2", command=lambda: self.play_audio("music2.mp3"),
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=20).pack(pady=10)
        tk.Button(self.root, text="Exercise 3", command=lambda: self.play_audio("music3.mp3"),
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=20).pack(pady=10)

        tk.Button(self.root, text="Stop Audio", command=lambda: pygame.mixer.music.stop(),
                  font=FONT_MAIN, bg=BUTTON_COLOR, relief="flat", width=12).pack(pady=20)
        tk.Button(self.root, text="↩ Back", command=self.show_home,
                  font=("Georgia", 14), bg=BUTTON_COLOR, relief="flat", width=10).pack(pady=10)

    # ------------------ AUDIO FUNCTION ------------------ #
    def play_audio(self, file):
        try:
            pygame.mixer.music.load(file)
            pygame.mixer.music.play()
            messagebox.showinfo("MindCare", f"Now playing: {file}")
        except Exception as e:
            messagebox.showerror("MindCare", f"Could not play audio: {e}")

# ------------------ RUN APP ------------------ #
if __name__ == "__main__":
    root = tk.Tk()
    app = MindCareApp(root)
    root.mainloop()
