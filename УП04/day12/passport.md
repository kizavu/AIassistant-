# Паспорт AIassistant

AIassistant — консольный помощник по планированию поездок. Он формирует
маршруты и списки вещей через GigaChat API Сбера. Модель в коде — `Gigachat-2`.
История текущего диалога хранится в памяти процесса.

| Компонент | Проверенная версия или назначение |
|---|---|
| ОС | Ubuntu Server 24.04.5 LTS |
| Python внутри образа | 3.12.16 |
| Docker Engine | 29.10.1 |
| Docker Compose | v5.8.1 |
| `main.py`, `prompts.py` | Точка входа и системный промпт |
| `requirements.txt` | Зависимости Python |
| `Dockerfile`, `.dockerignore` | Сборка образа и исключения из контекста |
| `compose.yaml` | Параметры сервиса `agent` |
| `.env.example`, локальный `.env` | Шаблон и настройки `GIGACHAT_CREDENTIALS`, `GIGACHAT_SCOPE` |
| `certs/russian_trusted_root_ca_pem.crt` | Публичный корневой сертификат для TLS |

Для сборки нужен доступ к реестру Docker и PyPI, для запуска — исходящий HTTPS
к GigaChat. Также нужны права доступа к Docker и свободное место под образ и кэш
сборки. По измерению [day07](../day07/README.md) Docker показывал около 212 МБ
на образ. Минимальный объём памяти и диска отдельно не измерялся.
