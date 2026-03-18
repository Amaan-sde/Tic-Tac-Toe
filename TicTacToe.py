import tkinter as tk
from tkinter import messagebox
import time

# --- COLOR SCHEME ---
CYAN = "#00f2ff"   # ION (X)
PINK = "#ff007f"   # PLASMA (O)
DARK = "#050505"   # VOID
VOID_LIGHT = "#1a1a2e"

class NeonVoidOverdrive:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("NEON_VOID // OVERRIDE")
        self.root.geometry("500x700")
        self.root.configure(bg=DARK)
        
        self.player = "X"
        self.board = [""] * 9
        self.btns = []
        self.game_active = True
        
        self.setup_ui()

    def setup_ui(self):
        # 1. Top Status Bar (Animated Scanner)
        self.scanner_canvas = tk.Canvas(self.root, height=4, bg=DARK, highlightthickness=0)
        self.scanner_canvas.pack(fill="x", pady=(10, 0))
        self.scan_bar = self.scanner_canvas.create_rectangle(0, 0, 80, 4, fill=CYAN, outline="")
        self.animate_scanner()

        # 2. Hero Section
        self.hero_frame = tk.Frame(self.root, bg=DARK)
        self.hero_frame.pack(pady=30)

        self.status_tag = tk.Label(
            self.hero_frame, text=">>> CONNECTION SECURE", 
            font=("Courier", 10, "bold"), fg="#333", bg=DARK
        )
        self.status_tag.pack()

        self.display_text = tk.Label(
            self.hero_frame, text="ION_READY", 
            font=("Fixedsys", 40), fg=CYAN, bg=DARK
        )
        self.display_text.pack()

        # 3. The Interactive Grid
        self.glow_frame = tk.Frame(self.root, bg=CYAN, padx=2, pady=2)
        self.glow_frame.pack(expand=True)

        grid_bg = tk.Frame(self.glow_frame, bg=DARK, padx=15, pady=15)
        grid_bg.pack()

        for i in range(9):
            b = tk.Button(
                grid_bg, text=".", font=("Impact", 45), width=3, height=1,
                bg="#0a0a0a", fg="#111", relief="flat", borderwidth=0,
                activebackground=VOID_LIGHT, cursor="crosshair",
                command=lambda i=i: self.handle_input(i)
            )
            b.grid(row=i//3, column=i%3, padx=5, pady=5)
            # Hover Glow Effect
            b.bind("<Enter>", lambda e, btn=b: self.on_hover(btn))
            b.bind("<Leave>", lambda e, btn=b: self.on_leave(btn))
            self.btns.append(b)

        # 4. Footer Metadata
        self.footer = tk.Label(
            self.root, text="[ MANUAL REBOOT REQUIRED ON FATAL ERROR ]", 
            font=("Courier", 8), fg="#222", bg=DARK
        )
        self.footer.pack(side="bottom", pady=25)
        self.footer.bind("<Button-1>", lambda e: self.reset_core())

    def on_hover(self, btn):
        if btn['text'] == ".":
            btn.config(bg="#111", fg="#333")

    def on_leave(self, btn):
        if btn['text'] == ".":
            btn.config(bg="#0a0a0a", fg="#111")

    def animate_scanner(self):
        self.scanner_canvas.move(self.scan_bar, 7, 0)
        pos = self.scanner_canvas.coords(self.scan_bar)
        if pos[2] > 550:
            self.scanner_canvas.coords(self.scan_bar, -80, 0, 0, 4)
        self.root.after(30, self.animate_scanner)

    def handle_input(self, i):
        if self.board[i] == "" and self.game_active:
            self.board[i] = self.player
            current_color = CYAN if self.player == "X" else PINK
            self.btns[i].config(text=self.player, fg=current_color)
            
            if self.check_winner():
                self.game_active = False
                self.trigger_victory()
            elif "" not in self.board:
                self.game_active = False
                self.trigger_stalemate()
            else:
                self.player = "O" if self.player == "X" else "X"
                next_color = PINK if self.player == "O" else CYAN
                next_name = "PLASMA_CORE" if self.player == "O" else "ION_PULSE"
                
                # Dynamic UI Shift
                self.display_text.config(text=next_name, fg=next_color)
                self.glow_frame.config(bg=next_color)
                self.scanner_canvas.itemconfig(self.scan_bar, fill=next_color)

    def trigger_victory(self):
        winner = "ION" if self.player == "X" else "PLASMA"
        win_color = CYAN if self.player == "X" else PINK
        
        # Creative Win Lines
        messages = [
            f" {winner}: BREACH SUCCESSFUL ",
            f" {winner}: DOMINANCE ESTABLISHED ",
            f" {winner}: VAPORIZED OPPONENT ",
            f" {winner}: SYSTEM SEIZED "
        ]
        chosen_msg = random.choice(messages)
        
        self.display_text.config(text="OVERRIDE", fg="white")
        self.status_tag.config(text=chosen_msg, fg=win_color)
        self.glow_frame.config(bg="white")
        
        # Flash effect
        self.root.after(200, lambda: self.glow_frame.config(bg=win_color))
        messagebox.showinfo("TERMINAL_LOG", f"CRITICAL_ALERT: {winner} HAS BYPASSED ALL PROTOCOLS.")
        self.reset_core()

    def trigger_stalemate(self):
        self.display_text.config(text="VOID_ERROR", fg="#777")
        self.status_tag.config(text=">>> DATA CORRUPTED: DRAW", fg="#555")
        self.glow_frame.config(bg="#222")
        messagebox.showwarning("TERMINAL_LOG", "STALEMATE DETECTED: THE VOID CONSUMES ALL DATA.")
        self.reset_core()

    def check_winner(self):
        wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
        for a, b, c in wins:
            if self.board[a] == self.board[b] == self.board[c] != "":
                return True
        return False

    def reset_core(self):
        self.board = [""] * 9
        self.player = "X"
        self.game_active = True
        self.display_text.config(text="ION_READY", fg=CYAN)
        self.glow_frame.config(bg=CYAN)
        self.status_tag.config(text=">>> CONNECTION SECURE", fg="#333")
        self.scanner_canvas.itemconfig(self.scan_bar, fill=CYAN)
        for b in self.btns:
            b.config(text=".", fg="#111", bg="#0a0a0a")

import random
if __name__ == "__main__":
    NeonVoidOverdrive().root.mainloop()