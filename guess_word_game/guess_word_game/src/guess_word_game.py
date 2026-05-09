import tkinter as tk
from tkinter import font as tkfont
import random

WORDS = {
    "ANIMALS": [
        "lion", "eagle", "whale", "crocodile", "penguin",
        "squirrel", "giraffe", "panther", "octopus", "butterfly",
        "flamingo", "cheetah", "dolphin", "leopard", "vulture",
        "jaguar", "gorilla", "hamster", "peacock", "mongoose",
    ],
    "FOOD": [
        "apple", "orange", "chocolate", "tomato", "melon",
        "cherry", "cucumber", "strawberry", "avocado", "pistachio",
        "artichoke", "peach", "mango", "pineapple", "blueberry",
        "walnut", "almond", "broccoli", "spinach", "asparagus",
    ],
    "COUNTRIES": [
        "turkey", "japan", "brazil", "australia", "mexico",
        "argentina", "netherlands", "portugal", "norway", "hungary",
        "indonesia", "kazakhstan", "colombia", "tanzania", "zimbabwe",
        "sweden", "denmark", "finland", "singapore", "morocco",
    ],
    "COLORS": [
        "yellow", "blue", "green", "pink", "orange",
        "purple", "grey", "white", "black", "brown",
        "crimson", "indigo", "turquoise", "magenta", "scarlet",
        "lavender", "teal", "maroon", "beige", "cyan",
    ],
    "JOBS": [
        "doctor", "engineer", "teacher", "lawyer", "pilot",
        "architect", "pharmacist", "journalist", "veterinarian", "psychologist",
        "economist", "diplomat", "surgeon", "astronomer", "biologist",
        "chemist", "dentist", "accountant", "detective", "librarian",
    ],
    "SPORTS": [
        "football", "basketball", "volleyball", "swimming", "tennis",
        "boxing", "gymnastics", "athletics", "fencing", "skiing",
        "cycling", "archery", "weightlifting", "hockey", "wrestling",
        "cricket", "baseball", "badminton", "sailing", "kayaking",
    ],
}

EN_ALPHABET_ROWS = [
    list("abcdefg"),
    list("hijklmn"),
    list("opqrstu"),
    list("vwxyz"),
]
EN_ALPHABET = set(h for row in EN_ALPHABET_ROWS for h in row)
MAX_LIVES = 7

CAT_ICON = {
    "ANIMALS":   "🐾",
    "FOOD":      "🍎",
    "COUNTRIES": "🌍",
    "COLORS":    "🎨",
    "JOBS":      "💼",
    "SPORTS":    "⚽",
}

C = {
    "bg":     "#05060e",
    "panel":  "#090c1a",
    "pan2":   "#0e1222",
    "pan3":   "#14192e",
    "border": "#1c2240",
    "bord2":  "#28305a",
    "acc":    "#4c1d9e",
    "acc2":   "#6d28d9",
    "acc3":   "#a07cf8",
    "acc4":   "#c8b5ff",
    "grn":    "#053d30",
    "grn2":   "#047857",
    "grn3":   "#2dd4a0",
    "grn4":   "#9fecda",
    "red":    "#5e1010",
    "red2":   "#b83232",
    "red3":   "#f07060",
    "red4":   "#f9c4be",
    "yel2":   "#a35000",
    "yel3":   "#f09e0a",
    "yel4":   "#fde596",
    "cy3":    "#22e8f0",
    "text":   "#d8dcf4",
    "txt2":   "#6878a8",
    "mut":    "#1e2444",
    "mut2":   "#404c80",
    "white":  "#ffffff",
    "wood":   "#5e3012",
    "wood2":  "#9a5a24",
    "wood3":  "#c48248",
    "rope":   "#c8a040",
    "body":   "#a060f8",
}


class WordGuess(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Guess Word")
        self.configure(bg=C["bg"])
        self.state("zoomed")
        self.minsize(1250, 750)

        self.F = {
            "logo":  tkfont.Font(family="Consolas", size=16, weight="bold"),
            "logos": tkfont.Font(family="Segoe UI", size=9),
            "lbl":   tkfont.Font(family="Segoe UI", size=8, weight="bold"),
            "stat":  tkfont.Font(family="Consolas", size=16, weight="bold"),
            "cat":   tkfont.Font(family="Segoe UI", size=9, weight="bold"),
            "btn":   tkfont.Font(family="Segoe UI", size=10, weight="bold"),
            "tiny":  tkfont.Font(family="Segoe UI", size=8),
            "kw":    tkfont.Font(family="Consolas", size=30, weight="bold"),
            "pill":  tkfont.Font(family="Segoe UI", size=10, weight="bold"),
            "hcnt":  tkfont.Font(family="Consolas", size=10, weight="bold"),
            "msg":   tkfont.Font(family="Segoe UI", size=12, weight="bold"),
            "heart": tkfont.Font(family="Segoe UI", size=14),
            "entry": tkfont.Font(family="Consolas", size=22, weight="bold"),
            "kbd":   tkfont.Font(family="Consolas", size=22, weight="bold"),
            "gw":    tkfont.Font(family="Consolas", size=11, weight="bold"),
            "gm":    tkfont.Font(family="Segoe UI", size=9),
        }

        self.word       = ""
        self.correct    = set()
        self.wrong      = []
        self.lives      = MAX_LIVES
        self.over       = False
        self.category   = list(WORDS.keys())[0]
        self.score      = 0
        self.games      = 0
        self.wins       = 0
        self.streak     = 0
        self._anim_id   = None
        self._particles = []
        self.history    = []

        self._build_ui()
        self._new_game()

        self.bind("<Escape>",   lambda e: self.destroy())
        self.bind("<F11>",      self._toggle_fs)
        self.bind("<KeyPress>", self._global_key)

    def _toggle_fs(self, _=None):
        self.state("normal" if self.state() == "zoomed" else "zoomed")

    def _global_key(self, event):
        if self.over:
            return
        ch = event.char
        if ch and len(ch) == 1 and ch.lower() in EN_ALPHABET:
            self.letter_var.set(ch.lower())
            self._guess()

    def _build_ui(self):
        root = tk.Frame(self, bg=C["bg"])
        root.pack(fill="both", expand=True)

        left = tk.Frame(root, bg=C["bg"], width=352)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)

        lf = tk.Frame(left, bg=C["bg"])
        lf.pack(fill="x", padx=18, pady=(18, 6))
        tk.Label(lf, text="◈  guess word",
                 font=self.F["logo"], bg=C["bg"], fg=C["acc3"]).pack(anchor="w")
        tk.Label(lf, text="guess the letters  ·  save the man",
                 font=self.F["logos"], bg=C["bg"], fg=C["mut2"]).pack(anchor="w", pady=(1, 0))

        self._hr(left)

        sp = tk.Frame(left, bg=C["panel"],
                      highlightthickness=1, highlightbackground=C["border"])
        sp.pack(fill="x", padx=14, pady=2)
        sg = tk.Frame(sp, bg=C["panel"])
        sg.pack(padx=6, pady=8, fill="x")
        sg.columnconfigure((0, 1, 2), weight=1)

        for i, (lbl, attr, clr) in enumerate([
            ("SCORE",  "lb_score",  C["acc3"]),
            ("STREAK", "lb_streak", C["yel3"]),
            ("WIN %",  "lb_wins",   C["grn3"]),
        ]):
            col = tk.Frame(sg, bg=C["panel"])
            col.grid(row=0, column=i, padx=6, sticky="ew")
            tk.Label(col, text=lbl, font=self.F["lbl"],
                     bg=C["panel"], fg=C["mut"]).pack()
            lb = tk.Label(col, text="0", font=self.F["stat"],
                          bg=C["panel"], fg=clr)
            lb.pack()
            setattr(self, attr, lb)

        self._hr(left)

        tk.Label(left, text="CATEGORY", font=self.F["lbl"],
                 bg=C["bg"], fg=C["mut"]).pack(anchor="w", padx=18, pady=(0, 4))

        kf = tk.Frame(left, bg=C["bg"])
        kf.pack(fill="x", padx=12, pady=(0, 2))
        kf.columnconfigure((0, 1), weight=1)

        self.cat_btns = {}
        for i, cat in enumerate(WORDS):
            icon = CAT_ICON.get(cat, "")
            b = tk.Button(kf, text=f"{icon}  {cat}",
                          font=self.F["cat"],
                          bg=C["pan2"], fg=C["mut2"],
                          activebackground=C["acc2"], activeforeground=C["white"],
                          relief="flat", bd=0, padx=6, pady=7,
                          cursor="hand2", anchor="w",
                          highlightthickness=1, highlightbackground=C["border"],
                          command=lambda c=cat: self._set_category(c))
            b.grid(row=i // 2, column=i % 2, padx=3, pady=2, sticky="ew")
            self.cat_btns[cat] = b

        self._hr(left)

        self.canvas = tk.Canvas(left, width=300, height=295,
                                bg=C["panel"],
                                highlightthickness=1,
                                highlightbackground=C["border"])
        self.canvas.pack(padx=14, pady=2)

        tk.Button(left, text="↺   new game",
                  font=self.F["btn"],
                  bg=C["acc2"], fg=C["white"],
                  activebackground=C["acc3"], activeforeground=C["bg"],
                  relief="flat", bd=0, padx=14, pady=9,
                  cursor="hand2", command=self._new_game
                  ).pack(fill="x", padx=14, pady=(10, 14))

        tk.Frame(root, bg=C["border"], width=1).pack(side="left", fill="y")

        center = tk.Frame(root, bg=C["bg"])
        center.pack(side="left", fill="both", expand=True)

        ic = tk.Frame(center, bg=C["bg"])
        ic.pack(fill="both", expand=True, padx=44)

        tk.Frame(ic, bg=C["bg"], height=18).pack()

        kw_f = tk.Frame(ic, bg=C["bg"])
        kw_f.pack()

        pill_row = tk.Frame(kw_f, bg=C["bg"])
        pill_row.pack(pady=(0, 6))

        pill_wrap = tk.Frame(pill_row, bg=C["pan3"],
                             highlightthickness=1, highlightbackground=C["bord2"])
        pill_wrap.pack(side="left")
        self.lb_pill = tk.Label(pill_wrap, text="",
                                font=self.F["pill"],
                                bg=C["pan3"], fg=C["acc3"],
                                padx=14, pady=4)
        self.lb_pill.pack()

        self.lb_lcount = tk.Label(pill_row, text="",
                                  font=self.F["hcnt"],
                                  bg=C["bg"], fg=C["cy3"],
                                  padx=10, pady=4)
        self.lb_lcount.pack(side="left")

        self.lb_word = tk.Label(kw_f, text="",
                                font=self.F["kw"], bg=C["bg"], fg=C["text"])
        self.lb_word.pack(pady=(6, 4))

        self.lb_msg = tk.Label(ic, text="",
                               font=self.F["msg"], bg=C["bg"], fg=C["yel3"],
                               wraplength=580, justify="center")
        self.lb_msg.pack(pady=4)

        lives_f = tk.Frame(ic, bg=C["bg"])
        lives_f.pack(pady=4)
        self.lives_f = tk.Frame(lives_f, bg=C["bg"])
        self.lives_f.pack(pady=2)

        self._hr(ic)
        gf = tk.Frame(ic, bg=C["pan2"],
                      highlightthickness=1, highlightbackground=C["border"])
        gf.pack(fill="x", pady=4)
        gi = tk.Frame(gf, bg=C["pan2"])
        gi.pack(padx=16, pady=10)

        tk.Label(gi, text="type a letter  ·  or use the keyboard below",
                 font=self.F["lbl"], bg=C["pan2"], fg=C["mut"]).pack(anchor="w")

        row = tk.Frame(gi, bg=C["pan2"])
        row.pack(fill="x", pady=6)

        self.letter_var = tk.StringVar()
        self.entry = tk.Entry(row, textvariable=self.letter_var,
                              font=self.F["entry"], width=3,
                              bg=C["pan3"], fg=C["acc4"],
                              insertbackground=C["acc3"],
                              relief="flat", justify="center",
                              highlightthickness=2,
                              highlightbackground=C["acc2"],
                              highlightcolor=C["acc3"])
        self.entry.pack(side="left", ipady=5, padx=(0, 10))
        self.entry.bind("<KeyRelease>", self._filter_input)
        self.entry.bind("<Return>", lambda _: self._guess())

        self.btn_guess = tk.Button(row, text="guess  →",
                                   font=self.F["btn"],
                                   bg=C["acc2"], fg=C["white"],
                                   activebackground=C["acc3"],
                                   activeforeground=C["bg"],
                                   relief="flat", bd=0, padx=20, pady=8,
                                   cursor="hand2", command=self._guess)
        self.btn_guess.pack(side="left")

        self._hr(ic)

        kbd_f = tk.Frame(ic, bg=C["bg"])
        kbd_f.pack(pady=10, fill="x")
        self.kbd_btns = {}

        for row_letters in EN_ALPHABET_ROWS:
            sf = tk.Frame(kbd_f, bg=C["bg"])
            sf.pack(pady=5)
            for letter in row_letters:
                b = tk.Button(sf, text=letter,
                              font=self.F["kbd"],
                              width=6, height=1,
                              bg=C["pan3"], fg=C["txt2"],
                              activebackground=C["acc2"],
                              activeforeground=C["white"],
                              relief="flat", bd=0,
                              highlightthickness=1,
                              highlightbackground=C["bord2"],
                              cursor="hand2",
                              command=lambda l=letter: self._kbd_press(l))
                b.pack(side="left", padx=4)
                self.kbd_btns[letter] = b

        tk.Frame(root, bg=C["border"], width=1).pack(side="left", fill="y")
        right = tk.Frame(root, bg=C["bg"], width=380)
        right.pack(side="left", fill="y")
        right.pack_propagate(False)

        sh = tk.Frame(right, bg=C["bg"])
        sh.pack(fill="x", padx=15, pady=(16, 4))
        tk.Label(sh, text="HISTORY", font=self.F["logo"],
                 bg=C["bg"], fg=C["mut2"]).pack(side="left", anchor="w")
        tk.Button(sh, text="⟳",
                  font=self.F["btn"],
                  bg=C["pan3"], fg=C["mut2"],
                  activebackground=C["red2"], activeforeground=C["white"],
                  relief="flat", bd=0, padx=8, pady=2, cursor="hand2",
                  highlightthickness=1, highlightbackground=C["border"],
                  command=self._clear_history
                  ).pack(side="right")

        self._hr(right)
        self.history_frame = tk.Frame(right, bg=C["bg"])
        self.history_frame.pack(fill="both", expand=True, padx=10)

        tk.Label(right, text="latest games on top",
                 font=self.F["tiny"], bg=C["bg"], fg=C["mut"]
                 ).pack(side="bottom", pady=8)

    def _hr(self, p):
        tk.Frame(p, bg=C["border"], height=1).pack(fill="x", padx=10, pady=8)

    def _add_history(self, word, category, lives_left, won):
        self.history.insert(0, (word, category, lives_left, won))
        self._show_history()

    def _clear_history(self):
        self.history.clear()
        self._show_history()

    def _show_history(self):
        for w in self.history_frame.winfo_children():
            w.destroy()

        if not self.history:
            tk.Label(self.history_frame, text="no games yet",
                     font=self.F["gm"], bg=C["bg"], fg=C["mut"]
                     ).pack(pady=20)
            return

        for i, (word, category, lives_left, won) in enumerate(self.history[:22]):
            bg   = C["panel"] if i % 2 == 0 else C["pan2"]
            clr  = C["grn3"] if won else C["red3"]
            sym  = "✓" if won else "✗"
            icon = CAT_ICON.get(category, "")

            card = tk.Frame(self.history_frame, bg=bg, pady=8,
                            highlightthickness=1, highlightbackground=C["border"])
            card.pack(fill="x", pady=2)

            inner = tk.Frame(card, bg=bg)
            inner.pack(padx=12, pady=5, fill="x")

            r1 = tk.Frame(inner, bg=bg)
            r1.pack(fill="x")
            tk.Label(r1, text=sym, font=self.F["kw"],
                     bg=bg, fg=clr, width=2).pack(side="left")
            # Değişiklik burada yapıldı: word.upper() -> word.lower()
            tk.Label(r1, text=word.lower(),
                     font=self.F["gw"], bg=bg, fg=C["text"]).pack(side="left", padx=5)
            tk.Label(r1, text=f"{lives_left}/{MAX_LIVES}♥",
                     font=self.F["gm"], bg=bg, fg=clr).pack(side="right")

            r2 = tk.Frame(inner, bg=bg)
            r2.pack(fill="x")
            tk.Label(r2, text=f"   {icon} {category}",
                     font=self.F["gm"], bg=bg, fg=C["mut2"]).pack(side="left")

    def _set_category(self, cat):
        self.category = cat
        self._new_game()

    def _new_game(self):
        if self._anim_id:
            self.after_cancel(self._anim_id)
            self._anim_id = None
        self._particles = []

        self.word    = random.choice(WORDS[self.category])
        self.correct = set()
        self.wrong   = []
        self.lives   = MAX_LIVES
        self.over    = False

        self.entry.config(state="normal")
        self.btn_guess.config(state="normal")
        self.letter_var.set("")
        self.entry.focus()

        for b in self.kbd_btns.values():
            b.config(bg=C["pan3"], fg=C["txt2"], state="normal",
                     highlightbackground=C["bord2"])

        for c, b in self.cat_btns.items():
            if c == self.category:
                b.config(bg=C["acc2"], fg=C["white"],
                         highlightbackground=C["acc3"])
            else:
                b.config(bg=C["pan2"], fg=C["mut2"],
                         highlightbackground=C["border"])

        self.lb_msg.config(text="")
        self._render()

    def _filter_input(self, _=None):
        v = self.letter_var.get()
        if v:
            self.letter_var.set(v[-1].lower())

    def _kbd_press(self, letter):
        if self.over:
            return
        self.letter_var.set(letter)
        self._guess()

    def _guess(self):
        if self.over:
            return

        h = self.letter_var.get().strip().lower()
        self.letter_var.set("")

        if not h or len(h) != 1 or h not in EN_ALPHABET:
            self.lb_msg.config(text="please enter a valid letter.", fg=C["red3"])
            return

        if h in self.correct or h in self.wrong:
            return

        if h in self.word:
            self.correct.add(h)
            self._kbd_color(h, C["grn2"], C["white"])
            self.lb_msg.config(text="")
            self._flash(C["grn3"], 6)

            if all(c in self.correct for c in self.word):
                self._win()
                return
        else:
            self.wrong.append(h)
            self.lives -= 1
            self._kbd_color(h, C["red2"], C["white"])

            if self.lives == 0:
                self._lose()
                return

            self.lb_msg.config(text="")

        self._render()
        self.entry.focus()

    def _win(self):
        self.over    = True
        pts          = 100 + self.lives * 20 + len(self.word) * 5
        self.score  += pts
        self.wins   += 1
        self.streak += 1
        self.games  += 1
        self._render()
        self.lb_msg.config(text=f"🎉  '{self.word}' — well done!  +{pts} pts",
                           fg=C["grn3"])
        self._update_score()
        self._add_history(self.word, self.category, self.lives, True)
        self.entry.config(state="disabled")
        self.btn_guess.config(state="disabled")
        self._confetti_start()

    def _lose(self):
        self.over   = True
        self.streak = 0
        self.games += 1
        self._render()
        self.lb_msg.config(text=f"💀  out of lives  ·  the word was:  {self.word}",
                           fg=C["red3"])
        self._update_score()
        self._add_history(self.word, self.category, 0, False)
        self.entry.config(state="disabled")
        self.btn_guess.config(state="disabled")

    def _kbd_color(self, h, bg, fg):
        if h in self.kbd_btns:
            self.kbd_btns[h].config(bg=bg, fg=fg, state="disabled",
                                    highlightbackground=bg)

    def _update_score(self):
        self.lb_score.config(text=str(self.score))
        self.lb_streak.config(text=str(self.streak))
        pct = int(self.wins / max(self.games, 1) * 100)
        self.lb_wins.config(text=f"{pct}%")

    def _render(self):
        self._draw_gallows()
        self._show_word()
        self._show_lives()

    def _show_word(self):
        won = all(c in self.correct for c in self.word)
        parts = []
        for letter in self.word:
            if letter in self.correct:
                parts.append(letter)
            elif self.over and not won:
                parts.append(f"[{letter}]")
            else:
                parts.append("_")

        text = "  ".join(parts)
        clr  = C["grn3"] if won else (C["red3"] if self.over else C["text"])
        self.lb_word.config(text=text, fg=clr)

        icon = CAT_ICON.get(self.category, "")
        self.lb_pill.config(text=f"{icon}  {self.category}")
        self.lb_lcount.config(text=f"{len(self.word)} letters")

    def _show_lives(self):
        for w in self.lives_f.winfo_children():
            w.destroy()
        for i in range(MAX_LIVES):
            full = i < self.lives
            clr  = C["red2"] if full else C["mut"]
            sym  = "♥" if full else "♡"
            tk.Label(self.lives_f, text=sym, font=self.F["heart"],
                     bg=C["bg"], fg=clr).pack(side="left", padx=2)

    def _draw_gallows(self):
        cv = self.canvas
        cv.delete("all")
        W, H = 300, 295

        for x in range(0, W + 1, 20):
            cv.create_line(x, 0, x, H, fill="#080b18", width=1)
        for y in range(0, H + 1, 20):
            cv.create_line(0, y, W, y, fill="#080b18", width=1)

        n    = len(self.wrong)
        won  = self.over and all(c in self.correct for c in self.word)
        aclr = C["grn3"] if won else (C["red3"] if self.over else C["body"])

        cv.create_oval(65, 278, 215, 293, fill="#020308", outline="")
        cv.create_rectangle(20, 271, 250, 280, fill=C["wood"], outline="")
        cv.create_line(20, 271, 250, 271, fill=C["wood3"], width=2)
        cv.create_rectangle(61, 17, 80, 271, fill=C["wood"], outline="")
        cv.create_line(80, 17, 80, 271, fill=C["wood3"], width=2)
        cv.create_line(61, 17, 61, 271, fill="#32180a", width=1)
        cv.create_rectangle(61, 13, 180, 24, fill=C["wood"], outline="")
        cv.create_line(61, 13, 180, 13, fill=C["wood3"], width=2)
        cv.create_line(67, 86, 116, 17, fill=C["wood2"], width=4, capstyle="round")
        cv.create_line(69, 86, 118, 17, fill=C["wood3"], width=1, capstyle="round")

        rope_clr = C["red2"] if n >= MAX_LIVES else C["rope"]
        for y in range(17, 60, 5):
            cv.create_line(174, y, 174, y + 3, fill=rope_clr, width=3)

        cx, cy = 174, 86

        if n >= 1:
            cv.create_oval(148, 61, 200, 113, fill="#12002a", outline="")
            cv.create_oval(146, 59, 200, 113, outline=aclr, fill=C["pan2"], width=3)
            if won:
                cv.create_arc(cx - 14, cy - 10, cx - 4, cy, start=0, extent=180, style="arc", outline=C["grn3"], width=2)
                cv.create_arc(cx + 4, cy - 10, cx + 14, cy, start=0, extent=180, style="arc", outline=C["grn3"], width=2)
                cv.create_arc(cx - 10, cy + 2, cx + 10, cy + 14, start=180, extent=180, style="arc", outline=C["grn3"], width=2)
            elif self.over:
                for ox in [-11, 5]:
                    cv.create_line(cx + ox, cy - 9, cx + ox + 8, cy - 1, fill=C["red3"], width=2)
                    cv.create_line(cx + ox + 8, cy - 9, cx + ox, cy - 1, fill=C["red3"], width=2)
                cv.create_arc(cx - 10, cy + 4, cx + 10, cy + 14, start=0, extent=180, style="arc", outline=C["red3"], width=2)
            else:
                for ox in [-11, 5]:
                    cv.create_oval(cx + ox, cy - 9, cx + ox + 8, cy + 1, fill=C["bg"], outline=aclr, width=1)
                    cv.create_oval(cx + ox + 1, cy - 7, cx + ox + 5, cy - 3, fill=aclr, outline="")
                cv.create_line(cx - 7, cy + 8, cx + 7, cy + 8, fill=aclr, width=2, capstyle="round")
        else:
            cv.create_oval(146, 59, 200, 113, outline=C["mut"], fill="", width=1, dash=(3, 6))

        if n >= 2: cv.create_line(174, 113, 174, 192, fill=aclr, width=5, capstyle="round")
        else: cv.create_line(174, 113, 174, 192, fill=C["mut"], width=1, dash=(3, 6))

        if n >= 3:
            cv.create_line(174, 138, 132, 170, fill=aclr, width=4, capstyle="round")
            cv.create_line(132, 170, 122, 182, fill=aclr, width=3, capstyle="round")
        else: cv.create_line(174, 138, 132, 170, fill=C["mut"], width=1, dash=(3, 6))

        if n >= 4:
            cv.create_line(174, 138, 216, 170, fill=aclr, width=4, capstyle="round")
            cv.create_line(216, 170, 226, 182, fill=aclr, width=3, capstyle="round")
        else: cv.create_line(174, 138, 216, 170, fill=C["mut"], width=1, dash=(3, 6))

        if n >= 5:
            cv.create_line(174, 192, 144, 244, fill=aclr, width=4, capstyle="round")
            cv.create_line(144, 244, 130, 250, fill=aclr, width=3, capstyle="round")
        else: cv.create_line(174, 192, 144, 244, fill=C["mut"], width=1, dash=(3, 6))

        if n >= 6:
            cv.create_line(174, 192, 204, 244, fill=aclr, width=4, capstyle="round")
            cv.create_line(204, 244, 218, 250, fill=aclr, width=3, capstyle="round")
        else: cv.create_line(174, 192, 204, 244, fill=C["mut"], width=1, dash=(3, 6))

        hclr = C["grn3"] if self.lives > 3 else C["yel3"] if self.lives > 1 else C["red3"]
        cv.create_text(150, 276, text=f"{self.lives}/{MAX_LIVES} lives", font=("Consolas", 10, "bold"), fill=hclr)

    def _flash(self, clr, n=6):
        if n <= 0:
            won = all(c in self.correct for c in self.word)
            self.lb_word.config(fg=C["grn3"] if won else C["text"])
            return
        self.lb_word.config(fg=clr if n % 2 == 0 else C["text"])
        self.after(65, lambda: self._flash(clr, n - 1))

    def _confetti_start(self):
        self.canvas.delete("confetti")
        self._particles = []
        palette = [C["acc3"], C["grn3"], C["yel3"], C["cy3"], C["red3"], C["acc4"]]
        for _ in range(55):
            x   = random.randint(8, 280)
            y   = random.randint(-15, 15)
            vx  = random.uniform(-2.2, 2.2)
            vy  = random.uniform(1.8, 5.5)
            clr = random.choice(palette)
            sz  = random.randint(4, 11)
            if random.random() > 0.4:
                obj = self.canvas.create_rectangle(x, y, x + sz, y + sz, fill=clr, outline="", tags="confetti")
            else:
                obj = self.canvas.create_oval(x, y, x + sz, y + sz, fill=clr, outline="", tags="confetti")
            self._particles.append([obj, x, y, vx, vy])
        self._confetti_step()

    def _confetti_step(self):
        remaining = []
        for p in self._particles:
            obj, x, y, vx, vy = p
            nvy = vy + 0.2
            nvx = vx * 0.985
            self.canvas.move(obj, nvx, nvy)
            ny = y + nvy
            p[1], p[2], p[3], p[4] = x + nvx, ny, nvx, nvy
            if ny < 272:
                remaining.append(p)
            else:
                self.canvas.delete(obj)
        self._particles = remaining
        if remaining:
            self._anim_id = self.after(18, self._confetti_step)


if __name__ == "__main__":
    WordGuess().mainloop()