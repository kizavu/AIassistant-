# Инструкция эксплуатации

| Рабочий каталог | Команда или действие | Ожидаемый результат |
|---|---|---|
| `~/projects` | `git clone https://github.com/kizavu/AIassistant-.git` | Получена копия проекта. Если клон уже есть, перейди в него |
| `~/projects/AIassistant-/AI-Agent` | `docker --version`, `systemctl is-active docker`, `sudo docker compose version` | Доступны версии Docker и Compose, служба возвращает `active` |
| Папка агента | `test -e .env || cp .env.example .env`, затем `chmod 600 .env` | Появился локальный файл конфигурации, существующий файл сохранён |
| Папка агента | `nano .env` | Указаны действующие `GIGACHAT_CREDENTIALS` и `GIGACHAT_SCOPE` |
| Папка агента | `sudo docker compose config --quiet` | Команда завершилась с кодом 0 |
| Папка агента | `sudo docker compose build` | Собран образ `my-ai-agent:1.0` |
| Папка агента | `sudo docker compose run --rm agent` | Агент показывает приглашение. Введи вопрос о поездке, дождись ответа и введи `выход` |
| Папка агента | `sudo docker compose down`, затем `sudo docker compose ps -a` | Сеть проекта удалена, список контейнеров проекта пуст |

После изменения кода, Dockerfile или зависимостей повтори `build` и
`run --rm agent` из папки агента. После изменения только `.env` достаточно
нового запуска. Используй `config --quiet` для проверки конфигурации.
