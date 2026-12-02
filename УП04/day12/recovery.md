# Резервирование и восстановление

Из корня клонированного GitHub-репозитория проверь версию и список файлов:

```bash
git rev-parse --short HEAD
git ls-files -- AI-Agent
git check-ignore AI-Agent/.env
git ls-files -- AI-Agent/.env
```

Последняя команда должна вернуть пустой вывод. Архивируется выбранная версия
Git. В список включены код, зависимости, документация, шаблон, Docker-файлы
и публичный сертификат. Локальный `.env`, кэш и история диалогов в архив
не входят.

```bash
umask 077
mkdir -p ~/up04-backup
chmod 700 ~/up04-backup
ARCHIVE=$(mktemp --suffix=.tar.gz ~/up04-backup/agent-day11.XXXXXX)
git archive --format=tar.gz -o "$ARCHIVE" HEAD -- \
  AI-Agent/main.py AI-Agent/prompts.py AI-Agent/requirements.txt \
  AI-Agent/README.md AI-Agent/.env.example AI-Agent/Dockerfile \
  AI-Agent/.dockerignore AI-Agent/compose.yaml \
  AI-Agent/certs/russian_trusted_root_ca_pem.crt
tar -tzf "$ARCHIVE"
RESTORE=$(mktemp -d ~/up04-restore.XXXXXX)
tar -xzf "$ARCHIVE" -C "$RESTORE"
cd "$RESTORE/AI-Agent"
ls -la
```

Из восстановленной папки создай `.env` из шаблона, установи права
`600` и заполни две переменные локально. Если есть защищённая рабочая
копия, её можно перенести командой
`install -m 600 /путь/к/рабочему/.env .env`. В восстановленной копии
`compose.yaml` замени тег на `my-ai-agent:restore-test`.

```bash
sudo docker compose -p up04-restore config --quiet
sudo docker compose -p up04-restore build
sudo docker compose -p up04-restore run --rm agent
sudo docker compose -p up04-restore run --rm agent
sudo docker compose -p up04-restore down
sudo docker compose -p up04-restore ps -a
```

В каждом сеансе отправь разный запрос и заверши диалог командой `выход`.
После `down` для проекта должен остаться пустой список контейнеров.
Храни архив локально. По окончании проверки удали `.env` из тестовой копии.
