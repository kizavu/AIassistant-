# AIassistant

Консольный помощник по планированию поездок. Формирует маршрут и список вещей по запросу. Системный промпт в `prompts.py` задаёт правила ответа, а `main.py` вызывает GigaChat API Сбера с параметром модели `Gigachat-2`.

## Что нужно

- Python 3.12, интернет и учётные данные GigaChat API.
- Файл доверенного сертификата `certs/russian_trusted_root_ca_pem.crt`. Копия входит в проект. Если поставщик обновит сертификат, замени её файлом из [инструкции GigaChat](https://developers.sber.ru/docs/ru/gigachat/guides/using-sdks).

## Настройка

Выполняй команды из папки `AI-Agent`. Скопируй `.env.example` в `.env` и заполни `GIGACHAT_CREDENTIALS` и `GIGACHAT_SCOPE` значениями из кабинета GigaChat. Храни `.env` локально. Если настройки отсутствуют или пусты, программа выводит инструкцию и завершает запуск до запроса к API.

## Установка и запуск

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Если команда `py -3.12` недоступна, укажи полный путь к установленному `python.exe` версии 3.12 вместо `py -3.12` при создании окружения.

**Linux**

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python main.py
```

## Пример

Введи «Составь двухдневный маршрут по Казани с бюджетом до 15 000 рублей». Уточни «Добавь музей» в следующем сообщении. Enter при первом приглашении отправляет пример поездки на Байкал. Команда `выход` завершает диалог.

## Ограничения

История хранится в памяти до завершения процесса. Маршруты и цены следует перепроверять. В Windows проверены локальные сценарии и два запроса к живому GigaChat. Для настройки используй Authorization Key как GIGACHAT_CREDENTIALS. Для личного доступа используется scope GIGACHAT_API_PERS. Команды для Linux составлены по структуре проекта.

## Запуск в Docker

Из папки `AI-Agent` собери образ:

```bash
sudo docker build -t my-ai-agent:1.0 .
```

Заполни локальный `.env` по шаблону `.env.example`. Docker передаст
`GIGACHAT_CREDENTIALS` и `GIGACHAT_SCOPE` как переменные окружения при запуске.
Для обращения к GigaChat контейнеру нужен доступ в интернет. Публичный
корневой сертификат копируется в образ из папки `certs`.

```bash
sudo docker run -it --name my-ai-run --env-file .env my-ai-agent:1.0
```

Введи вопрос о поездке. Команда `выход` завершает диалог. Повторно открыть
остановленный контейнер можно командой:

```bash
sudo docker start -ai my-ai-run
```

## Запуск через Docker Compose

Из каталога агента подготовь локальный `.env` по шаблону `.env.example`.
Проверь конфигурацию без вывода переменных окружения, собери образ и
запусти интерактивный сеанс:

```bash
sudo docker compose config --quiet
sudo docker compose build
sudo docker compose run --rm agent
```

Команда `выход` завершает сеанс. Повтори `sudo docker compose run --rm agent`,
чтобы начать новый диалог. Одноразовый контейнер удаляется автоматически,
а образ остаётся. После работы сеть проекта можно удалить командой
`sudo docker compose down`.
