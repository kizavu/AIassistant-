import argparse
import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from gigachat import GigaChat

from tools import run_agent

ROOT = Path(__file__).resolve().parent
DEFAULT_MODEL = "GigaChat-3-Lightning"
LOGGER = logging.getLogger("aiassistant")


def make_client(env_file):
    load_dotenv(env_file)
    key = os.getenv("GIGACHAT_CREDENTIALS", "").strip()
    scope = os.getenv("GIGACHAT_SCOPE", "").strip()
    if not key or not scope:
        raise SystemExit("Заполните GIGACHAT_CREDENTIALS и GIGACHAT_SCOPE в локальном .env.")
    return GigaChat(credentials=key, scope=scope,
                    model=os.getenv("GIGACHAT_MODEL", DEFAULT_MODEL),
                    ca_bundle_file=str(ROOT / "certs/russian_trusted_root_ca_pem.crt"),
                    timeout=60)


def dialog(client):
    history = []
    while True:
        try:
            question = input("Ваш вопрос (или «выход»): ").strip()
        except (EOFError, KeyboardInterrupt):
            return history
        if question.casefold() in {"выход", "exit", "quit"}:
            return history
        if not question:
            continue
        try:
            tool, answer, sources = run_agent(client, question)
        except Exception as error:
            LOGGER.error("Сбой: %s", type(error).__name__)
            print("Ошибка запроса. Проверьте числа, настройки и сеть.")
            continue
        history.append((question, answer))
        LOGGER.info("Успех: %s", tool)
        print(f"Инструмент: {tool}\n{answer}")
        print("Найденные источники:", ", ".join(sources) or "—")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AIassistant с базой знаний о поездках")
    parser.add_argument("--env-file", type=Path, default=ROOT / ".env")
    args = parser.parse_args()
    handler = logging.FileHandler(ROOT / "agent.log", encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
    LOGGER.addHandler(handler)
    LOGGER.setLevel(logging.INFO)
    LOGGER.propagate = False
    with make_client(args.env_file) as client:
        dialog(client)
