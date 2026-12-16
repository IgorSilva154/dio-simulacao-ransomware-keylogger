from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SANDBOX = ROOT / "sandbox"
ORIGINALS = SANDBOX / "originals"
ENCRYPTED = SANDBOX / "encrypted"
RESTORED = SANDBOX / "restored"
MARKER = SANDBOX / ".laboratorio_controlado"

SAMPLES = {
    "anotacoes.txt": "Arquivo fictício de anotacoes para o laboratorio de ransomware.\n",
    "relatorio.txt": "Relatorio ficticio: nenhuma informacao real ou confidencial.\n",
    "leia-me.txt": "Este arquivo foi criado automaticamente para o teste local.\n",
}


def main() -> None:
    for folder in (ORIGINALS, ENCRYPTED, RESTORED):
        folder.mkdir(parents=True, exist_ok=True)
    MARKER.write_text(
        "Pasta de laboratorio criada pelo projeto. Operacoes permitidas somente aqui.\n",
        encoding="utf-8",
    )
    for name, content in SAMPLES.items():
        target = ORIGINALS / name
        if not target.exists():
            target.write_text(content, encoding="utf-8")
            print(f"Criado: {target.relative_to(ROOT)}")
        else:
            print(f"Mantido (ja existia): {target.relative_to(ROOT)}")
    print("\nLaboratorio pronto. Os arquivos originais nao serao apagados ou alterados.")


if __name__ == "__main__":
    main()
