# Установка Docker Engine

Конфликтующие пакеты `docker.io`, `docker-compose`, `docker-compose-v2`, `podman-docker`, `containerd` и `runc` не были установлены. Удаление пакетов не понадобилось.

Использован [официальный APT-репозиторий Docker](https://docs.docker.com/engine/install/ubuntu/) для Ubuntu 24.04. Выполнены следующие шаги:

```bash
sudo apt update
sudo apt install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
```

В `/etc/apt/sources.list.d/docker.sources` добавлен источник:

```text
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: noble
Components: stable
Architectures: amd64
Signed-By: /etc/apt/keyrings/docker.asc
```

```bash
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
systemctl is-active docker
docker --version
docker compose version
sudo docker version --format '{{.Server.Version}}'
```

| Проверка | Результат |
|---|---|
| Служба Docker | `active` |
| Docker CLI | 29.10.1, сборка `c48360f` |
| Docker Engine | 29.10.1 |
| Docker Compose | v5.8.1 |

APT завершила установку без ошибок. Для работы с движком использовался `sudo docker`.

