# Среда и готовность

Дата — 1 декабря 2026 г. Работа выполнена в гостевой Ubuntu Server в VirtualBox.

| Проверка | Результат |
|---|---|
| Ubuntu и архитектура | Ubuntu 24.04.5 LTS, `x86_64` (`amd64`) |
| Сеанс Ubuntu | Пользователь `kahsapov` |
| Сеть | `getent hosts download.docker.com` вернула адреса, `curl -I` получил `HTTP/2 200` |
| Административные права | Проверка `sudo -n -v` успешна |
| Git и проект | Git 2.43.0. [Репозиторий](https://github.com/kizavu/AIassistant-) клонирован в Ubuntu. Агент находится в `~/projects/AIassistant-/AI-Agent` |
| Python | Python 3.12.3, в папке агента работает отдельное окружение `.venv` |
| Зависимости и инструкция | На месте `requirements.txt`, `README.md` и `.env.example`. В списке зависимостей `gigachat==0.2.4` и `python-dotenv==1.2.4` |
| Защита параметров | Права локального `.env` — `600`. `git check-ignore` подтверждает исключение `.env` и `.venv` |
| Запуск агента | Получены ответы живой модели в Ubuntu в [day05](../day05/deployment.md) |
| Результаты предыдущих работ | На месте [day03](../day03/conclusion.md), [day04](../day04/acceptance_act.md) и [day05](../day05/conclusion.md) |
| Docker до установки | `docker --version` вернула `Command 'docker' not found` |

