# Диагностика AIassistant

Команды выполняются в каталоге агента. Колонка «Результат» описывает
ожидаемую проверку после исправления.

| Симптом | Возможная причина | Проверка | Действие | Результат |
|---|---|---|---|---|
| Docker недоступен | Служба остановлена или нет прав | `systemctl is-active docker`, `sudo docker info` | При остановленной службе выполни `sudo systemctl start docker`. Для учебной VM используй `sudo docker` | Служба активна, движок отвечает |
| Compose сообщает, что нет `.env` | Локальный файл не подготовлен | `test -s .env`, `sudo docker compose config --quiet` | Восстанови файл по шаблону и установи права `600` | Конфигурация проходит проверку |
| `CERTIFICATE_VERIFY_FAILED` | Сертификат отсутствует или устарел | `test -r certs/russian_trusted_root_ca_pem.crt`. Проверь путь внутри образа командой `sudo docker compose run --rm --entrypoint sh agent -c 'test -r /app/certs/russian_trusted_root_ca_pem.crt'` | Сверь путь в коде и Dockerfile, обнови сертификат от поставщика и пересобери образ. Сохрани проверку TLS | Запрос проходит с проверкой сертификата |
| `401 Unauthorized` | Ключ недействителен или указан неверный scope | Локально проверь `GIGACHAT_CREDENTIALS` и `GIGACHAT_SCOPE` в `.env` и кабинете GigaChat | Обнови настройки локально и создай новый контейнер | Агент получает ответ API |
| `ModuleNotFoundError` | Зависимость отсутствует в образе | `sudo docker compose run --rm --entrypoint python agent -m pip check`. Сверь имя отсутствующего модуля с `requirements.txt` | Исправь список зависимостей и выполни `sudo docker compose build` | Зависимости согласованы, агент запускается |
| Compose отклоняет тип `build` | В YAML задан список вместо пути | `sudo docker compose config --quiet` | Восстанови `build: .` и повтори проверку | Проверка проходит. Ошибка воспроизведена в [day10](../day10/README.md) |
