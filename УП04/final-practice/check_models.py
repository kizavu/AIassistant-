import argparse
from pathlib import Path

from main import ROOT, make_client

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--env-file", type=Path, default=ROOT / ".env")
    args = parser.parse_args()
    with make_client(args.env_file) as client:
        try:
            for model in client.get_models().data:
                print(model.id_)
        except Exception as error:
            raise SystemExit(f"Ошибка: {type(error).__name__}") from None
