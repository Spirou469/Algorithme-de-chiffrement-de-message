import tkinter as tk
from tkinter import messagebox

# ─── ALGORITHME DE CHIFFREMENT ───────────────────────────────────────────────

def chiffrer(message, cle):
    resultat = ""
    for i, char in enumerate(message):
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            decalage = ord(cle[i % len(cle)].upper()) - ord('A')
            resultat += chr((ord(char) - base + decalage) % 26 + base)
        else:
            resultat += char
    return resultat

def dechiffrer(message_chiffre, cle):
    resultat = ""
    for i, char in enumerate(message_chiffre):
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            decalage = ord(cle[i % len(cle)].upper()) - ord('A')
            resultat += chr((ord(char) - base - decalage) % 26 + base)
        else:
            resultat += char
    return resultat

# ─── INTERFACE ───────────────────────────────────────────────────────────────

class MessengerSecret:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 Messenger Secret")
        self.root.geometry("600x700")
        self.root.configure(bg="#0a0a0f")
        self.root.resizable(False, False)

        self.mode = tk.StringVar(value="chiffrer")
        self.build_ui()

    def build_ui(self):
        # ── TITRE ──
        titre_frame = tk.Frame(self.root, bg="#0a0a0f")
        titre_frame.pack(pady=30)

        tk.Label(
            titre_frame, text="🔐", font=("Segoe UI Emoji", 36),
            bg="#0a0a0f", fg="#00ff88"
        ).pack()

        tk.Label(
            titre_frame, text="MESSENGER SECRET",
            font=("Courier New", 22, "bold"),
            bg="#0a0a0f", fg="#00ff88"
        ).pack()

        tk.Label(
            titre_frame, text="Chiffrez vos messages comme un hacker",
            font=("Courier New", 10),
            bg="#0a0a0f", fg="#555577"
        ).pack(pady=4)

        # ── SEPARATEUR ──
        tk.Frame(self.root, bg="#00ff88", height=1).pack(fill="x", padx=40)

        # ── TOGGLE MODE ──
        toggle_frame = tk.Frame(self.root, bg="#0a0a0f")
        toggle_frame.pack(pady=20)

        self.btn_chiffrer = tk.Button(
            toggle_frame, text="🔒  CHIFFRER",
            font=("Courier New", 11, "bold"),
            bg="#00ff88", fg="#0a0a0f",
            relief="flat", padx=20, pady=8,
            cursor="hand2",
            command=lambda: self.switch_mode("chiffrer")
        )
        self.btn_chiffrer.grid(row=0, column=0, padx=5)

        self.btn_dechiffrer = tk.Button(
            toggle_frame, text="🔓  DÉCHIFFRER",
            font=("Courier New", 11, "bold"),
            bg="#1a1a2e", fg="#00ff88",
            relief="flat", padx=20, pady=8,
            cursor="hand2",
            command=lambda: self.switch_mode("dechiffrer")
        )
        self.btn_dechiffrer.grid(row=0, column=1, padx=5)

        # ── CLÉ SECRÈTE ──
        cle_frame = tk.Frame(self.root, bg="#0a0a0f")
        cle_frame.pack(padx=40, pady=5, fill="x")

        tk.Label(
            cle_frame, text="🗝️  CLÉ SECRÈTE",
            font=("Courier New", 10, "bold"),
            bg="#0a0a0f", fg="#ffcc00"
        ).pack(anchor="w")

        self.cle_entry = tk.Entry(
            cle_frame,
            font=("Courier New", 13),
            bg="#1a1a2e", fg="#ffcc00",
            insertbackground="#ffcc00",
            relief="flat", bd=8,
            show="●"
        )
        self.cle_entry.pack(fill="x", pady=4, ipady=6)
        self.cle_entry.insert(0, "TIKTOK")

        # ── MESSAGE ENTRÉE ──
        msg_frame = tk.Frame(self.root, bg="#0a0a0f")
        msg_frame.pack(padx=40, pady=10, fill="x")

        self.label_input = tk.Label(
            msg_frame, text="✉️  TON MESSAGE",
            font=("Courier New", 10, "bold"),
            bg="#0a0a0f", fg="#00aaff"
        )
        self.label_input.pack(anchor="w")

        self.msg_input = tk.Text(
            msg_frame,
            font=("Courier New", 12),
            bg="#1a1a2e", fg="#ffffff",
            insertbackground="#ffffff",
            relief="flat", bd=8,
            height=4, wrap="word"
        )
        self.msg_input.pack(fill="x", pady=4)

        # ── BOUTON ACTION ──
        self.btn_action = tk.Button(
            self.root,
            text="🔒  CHIFFRER LE MESSAGE",
            font=("Courier New", 13, "bold"),
            bg="#00ff88", fg="#0a0a0f",
            relief="flat", padx=20, pady=12,
            cursor="hand2",
            command=self.action
        )
        self.btn_action.pack(pady=10)

        # ── RÉSULTAT ──
        res_frame = tk.Frame(self.root, bg="#0a0a0f")
        res_frame.pack(padx=40, pady=5, fill="x")

        tk.Label(
            res_frame, text="📤  RÉSULTAT",
            font=("Courier New", 10, "bold"),
            bg="#0a0a0f", fg="#00ff88"
        ).pack(anchor="w")

        self.resultat = tk.Text(
            res_frame,
            font=("Courier New", 12, "bold"),
            bg="#0d1f0d", fg="#00ff88",
            insertbackground="#00ff88",
            relief="flat", bd=8,
            height=4, wrap="word",
            state="disabled"
        )
        self.resultat.pack(fill="x", pady=4)

        # ── BOUTON COPIER ──
        self.btn_copier = tk.Button(
            self.root,
            text="📋  COPIER LE RÉSULTAT",
            font=("Courier New", 11),
            bg="#1a1a2e", fg="#00ff88",
            relief="flat", padx=15, pady=8,
            cursor="hand2",
            command=self.copier
        )
        self.btn_copier.pack(pady=5)

        # ── FOOTER ──
        tk.Label(
            self.root,
            text="⚡ Chiffrement Vigenère — Usage éducatif",
            font=("Courier New", 8),
            bg="#0a0a0f", fg="#333355"
        ).pack(side="bottom", pady=10)

    def switch_mode(self, mode):
        self.mode.set(mode)
        if mode == "chiffrer":
            self.btn_chiffrer.configure(bg="#00ff88", fg="#0a0a0f")
            self.btn_dechiffrer.configure(bg="#1a1a2e", fg="#00ff88")
            self.label_input.configure(text="✉️  TON MESSAGE")
            self.btn_action.configure(text="🔒  CHIFFRER LE MESSAGE")
        else:
            self.btn_chiffrer.configure(bg="#1a1a2e", fg="#00ff88")
            self.btn_dechiffrer.configure(bg="#00ff88", fg="#0a0a0f")
            self.label_input.configure(text="📩  MESSAGE CHIFFRÉ REÇU")
            self.btn_action.configure(text="🔓  DÉCHIFFRER LE MESSAGE")

        # Reset résultat
        self.resultat.configure(state="normal")
        self.resultat.delete("1.0", "end")
        self.resultat.configure(state="disabled")
        self.msg_input.delete("1.0", "end")

    def action(self):
        message = self.msg_input.get("1.0", "end").strip()
        cle = self.cle_entry.get().strip().upper()

        if not message:
            messagebox.showwarning("⚠️ Attention", "Écris un message !")
            return
        if not cle or not cle.isalpha():
            messagebox.showwarning("⚠️ Attention", "La clé doit contenir uniquement des lettres !")
            return

        if self.mode.get() == "chiffrer":
            res = chiffrer(message, cle)
        else:
            res = dechiffrer(message, cle)

        self.resultat.configure(state="normal")
        self.resultat.delete("1.0", "end")
        self.resultat.insert("1.0", res)
        self.resultat.configure(state="disabled")

    def copier(self):
        texte = self.resultat.get("1.0", "end").strip()
        if texte:
            self.root.clipboard_clear()
            self.root.clipboard_append(texte)
            self.btn_copier.configure(text="✅  COPIÉ !")
            self.root.after(2000, lambda: self.btn_copier.configure(text="📋  COPIER LE RÉSULTAT"))
        else:
            messagebox.showwarning("⚠️", "Rien à copier !")

# ─── LANCEMENT ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    root = tk.Tk()
    app = MessengerSecret(root)
    root.mainloop()
