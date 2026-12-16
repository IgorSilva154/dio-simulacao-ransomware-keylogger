"""Demonstracao reversivel de criptografia em copias dentro de ./sandbox.

Nao modifica nem remove os arquivos originais. Nao aceita caminhos externos.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

ROOT = Path(__file__).resolve().parents[1]
SANDBOX = ROOT / "sandbox"
ORIGINALS = SANDBOX / "originals"
ENCRYPTED = SANDBOX / "encrypted"
RESTORED = SANDBOX / "restored"
KEY_FILE = SANDBOX / ".chave_demo.key"
MARKER = SANDBOX / ".laboratorio_controlado"
NOTICE = SANDBOX / "AVISO-DE-RESGATE-SIMULADO.txt"


def require_lab() -> None:
    if not MARKER.is_file():
        raise SystemExit(
            "Pasta de laboratorio nao inicializada. Execute primeiro "
            "scripts/criar_arquivos_teste.py."
        )
    # Confere que os diretórios fixos continuam dentro da pasta do projeto.
    root_real = ROOT.resolve()
    sandbox_real = SANDBOX.resolve()
    if sandbox_real.parent != root_real:
        raise SystemExit("A pasta sandbox nao esta no local esperado; operacao cancelada.")
    for folder in (ORIGINALS, ENCRYPTED, RESTORED):
        resolved = folder.resolve()
        if sandbox_real not in resolved.parents:
            raise SystemExit("Caminho de laboratorio inesperado; operacao cancelada.")


def get_cipher() -> Fernet:
    if KEY_FILE.exists():
        key = KEY_FILE.read_bytes()
    else:
        key = Fernet.generate_key()
        KEY_FILE.write_bytes(key)
        try:
            KEY_FILE.chmod(0o600)
        except OSError:
            pass
        print("Chave de demonstracao criada em sandbox/.chave_demo.key (nao publique este arquivo).")
    return Fernet(key)


def encrypt_copies() -> None:
    require_lab()
    cipher = get_cipher()
    sources = sorted(p for p in ORIGINALS.iterdir() if p.is_file() and p.suffix.lower() == ".txt")
    if not sources:
        print("Nenhum arquivo .txt de teste encontrado em sandbox/originals.")
        return

    processed = 0
    for source in sources:
        destination = ENCRYPTED / f"{source.name}.fernet"
        if destination.exists():
            print(f"Ignorado (copia ja existe): {destination.name}")
            continue
        encrypted = cipher.encrypt(source.read_bytes())
        destination.write_bytes(encrypted)
        processed += 1
        print(f"Copia criptografada: {destination.relative_to(ROOT)}")

    NOTICE.write_text(
        "AVISO DE RESGATE — SIMULACAO EDUCACIONAL\n\n"
        "Este arquivo foi criado pelo laboratorio de Python. Nao houve ataque real.\n"
        "As copias criptografadas estao em sandbox/encrypted/.\n"
        "Os arquivos originais continuam intactos em sandbox/originals/.\n"
        "Para restaurar as copias, execute: python scripts/ransomware_simulado.py decrypt\n",
        encoding="utf-8",
    )
    print(f"\nConcluido: {processed} copia(s) criptografada(s). Originais preservados.")
    print(f"Mensagem ficticia: {NOTICE.relative_to(ROOT)}")


def decrypt_copies() -> None:
    require_lab()
    if not KEY_FILE.is_file():
        raise SystemExit("Chave da demonstracao nao encontrada. Nao e possivel restaurar.")
    cipher = get_cipher()
    encrypted_files = sorted(ENCRYPTED.glob("*.txt.fernet"))
    if not encrypted_files:
        print("Nenhuma copia criptografada encontrada em sandbox/encrypted.")
        return

    restored = 0
    for encrypted_file in encrypted_files:
        original_name = encrypted_file.name.removesuffix(".fernet")
        destination = RESTORED / original_name
        if destination.exists():
            print(f"Ignorado (restauracao ja existe): {destination.name}")
            continue
        try:
            plaintext = cipher.decrypt(encrypted_file.read_bytes())
        except InvalidToken:
            print(f"Falha de autenticacao; arquivo ignorado: {encrypted_file.name}")
            continue
        destination.write_bytes(plaintext)
        restored += 1
        print(f"Restaurado: {destination.relative_to(ROOT)}")

    print(f"\nConcluido: {restored} arquivo(s) restaurado(s). Originais continuam intactos.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simulador reversivel de ransomware em pasta de teste fixa.")
    parser.add_argument("action", choices=("encrypt", "decrypt"), help="Criptografar copias ou restaurar copias")
    args = parser.parse_args()
    if args.action == "encrypt":
        encrypt_copies()
    else:
        decrypt_copies()


if __name__ == "__main__":
    main()
