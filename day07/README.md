# День 7. Сборка Docker-образа AIassistant

AIassistant из УП.01 составляет маршруты поездок и работает через GigaChat.
Исходники и конфигурация сборки находятся в [УП01/AI-Agent](../../УП01/AI-Agent/).

## Среда

В предыдущей работе на Ubuntu Server 24.04.5 LTS были проверены Python
3.12.3, Docker Engine 29.10.1 и контейнер `hello-world`. Подробности в
[отчёте дня 6](../day06/conclusion.md). На Windows локальный Python 3.12.16
прошёл `pip check`. Также проверены синтаксис двух модулей и загрузка
корневого сертификата через Python SSL.

## Dockerfile

| Инструкция | Назначение |
|---|---|
| `FROM python:3.12-slim` | Базовый образ Python 3.12 |
| `WORKDIR /app` | Рабочая папка для запуска и относительного пути к сертификату |
| `ENV PYTHONUNBUFFERED=1` | Вывод сообщений без буферизации |
| `COPY requirements.txt .` и `RUN pip install …` | Установка зависимостей отдельным слоем до копирования исходников |
| `COPY main.py prompts.py ./` и `COPY certs/… certs/` | Копирование модулей и публичного корневого сертификата |
| `CMD ["python", "main.py"]` | Запуск консольного агента |

[.dockerignore](../../УП01/AI-Agent/.dockerignore) исключает `.venv`,
`venv`, `.env` и его варианты, `.git`, кэши Python и pytest, байткод,
журналы, историю диалога и файлы `.pem`, `.key`, `.p12`, `.pfx`.
Шаблон `.env.example` разрешён в контексте. В образ копируются только
файлы, явно указанные в [Dockerfile](../../УП01/AI-Agent/Dockerfile).

## Команды проверки и сборки

Из каталога агента в Ubuntu:

```bash
docker --version
systemctl is-active docker
sudo docker run --rm hello-world
git check-ignore .env
sudo docker build -t my-ai-agent:1.0 .
sudo docker image ls my-ai-agent
sudo docker run --rm --entrypoint python my-ai-agent:1.0 --version
```

Docker Engine 29.10.1 работал в Ubuntu, служба была активна, а
`hello-world` вывел приветствие. Сборка прошла успешно. Получен образ
`my-ai-agent:1.0`, ID `2d21c49effd0`. Внутри образа проверены Python
3.12.16, наличие корневого сертификата и отсутствие файла `.env`.
`pip` выдал предупреждение о запуске от root на этапе сборки. Установка
зависимостей завершилась успешно.

Результаты запуска и испытаний приведены в [day08](../day08/README.md).
