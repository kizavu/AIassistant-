# Руководство администратора

| Рабочий каталог | Команда или действие | Ожидаемый результат |
|---|---|---|
| `~/projects` | `git clone https://github.com/kizavu/AIassistant-.git` | Получена копия репозитория |
| `~/projects/AIassistant-` | `cd AI-Agent` | Открыт каталог с Dockerfile и compose.yaml |
| Папка агента | `systemctl is-active docker`, `sudo docker version`, `sudo docker compose version` | Служба активна, доступны версии клиента, сервера и Compose |
| Папка агента | `test -e .env \|\| cp .env.example .env`, затем `chmod 600 .env` | Шаблон скопирован при отсутствии локального файла |
| Папка агента | `nano .env` | Указаны `GIGACHAT_CREDENTIALS` для авторизации и `GIGACHAT_SCOPE` для области доступа |
| Папка агента | `test -r certs/russian_trusted_root_ca_pem.crt`, `git check-ignore .env` | Сертификат читается, Git игнорирует локальные настройки |
| Папка агента | `sudo docker compose config --quiet`, `sudo docker compose config --services` | Конфигурация проходит проверку, в списке есть `agent` |
| Папка агента | `sudo docker compose build` | Собран образ `my-ai-agent:1.0` |
| Папка агента | `sudo docker compose run --rm agent` | Агент принимает текстовый запрос о поездке |
| Папка агента | Ввести `выход`, затем выполнить `sudo docker compose ps -a` | Сеанс завершён, одноразовый контейнер удалён |
| Папка агента | Повторить `sudo docker compose run --rm agent` | Запущен новый диалог |
| Папка агента | `sudo docker compose down` | Сеть Compose-проекта удалена |

Локальные настройки получи из кабинета GigaChat или из защищённой
рабочей копии. В Git хранится шаблон `.env.example` и публичный
сертификат. Локальный `.env`, журналы и архивы храни отдельно.
После изменений в коде или зависимостях повтори сборку и запуск.
Для резервирования и проверки в отдельном каталоге используй
[инструкцию восстановления](../day12/recovery.md).
