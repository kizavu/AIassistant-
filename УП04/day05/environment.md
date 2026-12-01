# Среда эксплуатации

Дата — 1 декабря 2026 г.  
Агент — AIassistant, помощник по планированию поездок.  
Хост — Windows. Гостевая система — Ubuntu Server в VirtualBox.

| Проверка | Команда | Результат |
|---|---|---|
| ОС | `lsb_release -a` | Ubuntu 24.04.5 LTS, Noble Numbat |
| Пользователь | `whoami` | `kahsapov` |
| Домашняя папка | `pwd` | `/home/kahsapov` |
| Git | `git --version` | 2.43.0 |
| Python | `python3 --version` | 3.12.3 |
| Интерфейс и IP | `ip -br a` | `enp0s3`, `10.0.2.15/24` |
| Шлюз | `ip route` | `10.0.2.2` |
| Доступ по ICMP | `ping -c 4 -W 2 github.com` | Имя разрешилось, получено 0 из 4 ответов |
| Интернет | `git clone`, установка из PyPI, запросы GigaChat | HTTPS работал |
| Права администратора | `sudo -v` | Подтверждены |

Папка агента в Ubuntu — `/home/kahsapov/projects/AIassistant-/AI-Agent`.

