import json
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parent / "config.json"

PADRAO = {
    "tema": "light"
}

def carregar_config():
    if not CONFIG_PATH.exists():
        salvar_config(PADRAO)
        return PADRAO

    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except Exception:
        salvar_config(PADRAO)
        return PADRAO

def salvar_config(config):
    with open(CONFIG_PATH, "w", encoding="utf-8") as arquivo:
        json.dump(config, arquivo, indent=4, ensure_ascii=False)
