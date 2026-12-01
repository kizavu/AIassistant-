# Установка инструментов

Git 2.43.0, Python 3.12.3, `python3-pip` и `python3-venv` уже были установлены. Это подтвердили команды `git --version`, `python3 --version` и `dpkg-query -W git python3 python3-pip python3-venv`. Повторная установка системных пакетов не понадобилась.

На чистой Ubuntu команды установки:

```bash
sudo apt update
sudo apt install -y git python3 python3-pip python3-venv
```

Команды, выполненные в папке агента:

```bash
python3 -m venv .venv
source .venv/bin/activate
which python
python -m pip --version
python -m pip install -r requirements.txt
python -m pip check
```

`which python` показала `/home/kahsapov/projects/AIassistant-/AI-Agent/.venv/bin/python`. В окружении установлен pip 24.0. Прямые зависимости из `requirements.txt` установлены в указанных версиях: `gigachat 0.2.4` и `python-dotenv 1.2.4`.

Результат `python -m pip check` — `No broken requirements found.`

При предварительном вызове `sudo -n apt install` получено `sudo: a password is required`. Это означает, что для этой сессии требовалось подтверждение паролем. Наличие пакетов проверено через `dpkg-query`. Зависимости Python установлены внутри нового окружения без `sudo`.

