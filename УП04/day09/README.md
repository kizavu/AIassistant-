# День 9. Запуск AIassistant через Docker Compose

[compose.yaml](../../AI-Agent/compose.yaml) находится рядом с Dockerfile
агента. Для доступа к GigaChat используется локальный `.env`.

| Параметр | Назначение |
|---|---|
| `services.agent` | Описывает сервис консольного агента |
| `build: .` | Собирает образ из Dockerfile в текущем каталоге |
| `image: my-ai-agent:1.0` | Указывает имя и тег образа |
| `env_file: .env` | Передаёт переменные окружения при запуске |
| `stdin_open: true` | Оставляет стандартный ввод открытым |
| `tty: true` | Включает терминал для интерактивного сеанса |

Образ содержит Python, зависимости, код и публичный сертификат. Контейнер
создаётся из образа для отдельного запуска. Команда `run --rm` удаляет
контейнер после выхода, а образ остаётся для следующего сеанса.

## Проверка, сборка и запуск

В каталоге агента:

```bash
docker --version
sudo systemctl status docker --no-pager
sudo docker info
sudo docker compose version
git check-ignore .env
git ls-files -- .env
sudo docker compose config --quiet
sudo docker compose build
sudo docker compose run --rm agent
sudo docker compose run --rm agent
sudo docker compose ps -a
sudo docker compose images
sudo docker images my-ai-agent
```

## Результаты в Ubuntu Server

Docker Engine 29.10.1 (сборка `c48360f`) и Docker Compose v5.8.1.
Служба Docker была активна. Git подтвердил, что `.env` игнорируется
и отсутствует среди отслеживаемых файлов. Проверка конфигурации прошла,
образ `my-ai-agent:1.0` успешно собран.

| Запрос | Фактический результат |
|---|---|
| Двухдневный маршрут по Казани с посещением Кремля | GigaChat предложил план на два дня и включил Кремль и мечеть Кул-Шариф в первый день |
| Однодневный маршрут по Туле с посещением музея | Новый контейнер получил ответ с расписанием на один день, посещением музея и списком вещей |

После двух запусков с `--rm` команды `compose ps -a` и `compose images`
показали только заголовки таблиц. `docker image ls` подтвердил, что образ
остался. Для проверки управления создали контейнер `up04-check` без
`--rm`, посмотрели его журналы, подтвердили завершение с кодом `0`
и удалили этот контейнер командой `docker rm up04-check`.

Продолжение — [day10](../day10/README.md).
