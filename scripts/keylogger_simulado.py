"""Keylogger didatico e visivel: registra apenas teclas na caixa desta janela.

Nao usa hooks globais, nao fica oculto, nao inicia com o sistema e nao envia dados.
"""
from __future__ import annotations

from datetime import datetime
from pathlib import Path
import tkinter as tk

ROOT = Path(__file__).resolve().parents[1]
LOG_DIR = ROOT / "logs"
LOG_FILE = LOG_DIR / "teclas_simuladas.txt"


class KeyCaptureDemo:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Keylogger simulado — demonstração com consentimento")
        self.root.geometry("680x470")
        self.root.minsize(560, 400)
        self.enabled = tk.BooleanVar(value=False)
        self.notice = tk.StringVar(value="Captura desativada")

        title = tk.Label(root, text="Demonstração local de registro de teclas", font=("Segoe UI", 15, "bold"))
        title.pack(padx=16, pady=(16, 6), anchor="w")
        warning = tk.Label(
            root,
            text=("Este programa registra somente as teclas digitadas na caixa abaixo. "
                  "Não monitora outros aplicativos. Digite apenas uma frase fictícia; "
                  "não informe senhas ou dados pessoais."),
            justify="left", wraplength=640, fg="#8a3b12"
        )
        warning.pack(padx=16, pady=6, anchor="w")

        self.consent = tk.Checkbutton(
            root,
            text="Estou ciente e autorizo registrar as teclas digitadas nesta janela.",
            variable=self.enabled,
            command=self.toggle_capture,
        )
        self.consent.pack(padx=16, pady=10, anchor="w")

        self.text = tk.Text(root, height=10, wrap="word", font=("Consolas", 11))
        self.text.pack(fill="both", expand=True, padx=16, pady=8)
        self.text.insert("1.0", "Clique aqui e digite uma frase de teste...\n")
        self.text.bind("<KeyPress>", self.on_keypress)

        footer = tk.Frame(root)
        footer.pack(fill="x", padx=16, pady=(4, 16))
        tk.Label(footer, textvariable=self.notice).pack(side="left")
        tk.Button(footer, text="Limpar caixa", command=self.clear_text).pack(side="right")

        self.root.protocol("WM_DELETE_WINDOW", self.close)

    def toggle_capture(self) -> None:
        if self.enabled.get():
            LOG_DIR.mkdir(parents=True, exist_ok=True)
            self.notice.set(f"Captura ativa somente nesta janela — log: {LOG_FILE.name}")
        else:
            self.notice.set("Captura desativada")

    def on_keypress(self, event: tk.Event) -> None:
        if not self.enabled.get():
            return
        LOG_DIR.mkdir(parents=True, exist_ok=True)
        key_value = event.char if event.char and event.char.isprintable() else f"<{event.keysym}>"
        stamp = datetime.now().astimezone().isoformat(timespec="seconds")
        with LOG_FILE.open("a", encoding="utf-8") as handle:
            handle.write(f"{stamp}\t{key_value!r}\n")

    def clear_text(self) -> None:
        self.text.delete("1.0", "end")

    def close(self) -> None:
        self.enabled.set(False)
        self.root.destroy()


def main() -> None:
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        raise SystemExit(f"Nao foi possivel abrir a interface grafica Tkinter: {exc}") from exc
    KeyCaptureDemo(root)
    root.mainloop()


if __name__ == "__main__":
    main()
