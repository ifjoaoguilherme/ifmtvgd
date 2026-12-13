import json
from pathlib import Path

PASTA_DADOS = Path(__file__).resolve().parent / "dados"
ARQUIVO = PASTA_DADOS / "contatos.json"
BACKUP = PASTA_DADOS / "contatos_backup.json"


def ler_arquivo(caminho):
    with caminho.open("r", encoding="utf-8") as arquivo:
        agenda = json.load(arquivo)

    if not isinstance(agenda, list):
        raise ValueError("Formato inválido")

    for contato in agenda:
        if not isinstance(contato, dict):
            raise ValueError("Contato inválido")
        for campo in ("nome", "telefone", "email"):
            if campo not in contato or not isinstance(contato[campo], str):
                raise ValueError("Contato inválido")

    return agenda


def carregar():
    PASTA_DADOS.mkdir(exist_ok=True)

    if not ARQUIVO.exists():
        print("Nenhum contato salvo ainda. Começando com a agenda vazia.")
        return []

    try:
        agenda = ler_arquivo(ARQUIVO)
        print(f"{len(agenda)} contato(s) carregado(s) de dados/contatos.json.")
        return agenda
    except (OSError, json.JSONDecodeError, ValueError):
        print("Atenção: dados/contatos.json está estragado.")

    try:
        agenda = ler_arquivo(BACKUP)
        print(f"Recuperei {len(agenda)} contato(s) do backup.")
        return agenda
    except (OSError, json.JSONDecodeError, ValueError):
        print("Backup ausente ou estragado. Começando com a agenda vazia.")
        return []


def salvar(agenda):
    PASTA_DADOS.mkdir(exist_ok=True)

    if ARQUIVO.exists():
        try:
            ler_arquivo(ARQUIVO)
            texto = ARQUIVO.read_text(encoding="utf-8")
            BACKUP.write_text(texto, encoding="utf-8")
        except (OSError, json.JSONDecodeError, ValueError):
            pass

    with ARQUIVO.open("w", encoding="utf-8") as arquivo:
        json.dump(agenda, arquivo, ensure_ascii=False, indent=4)
