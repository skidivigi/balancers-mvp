# Keepalived + HAProxy MVP

Учебный проект для демонстрации HA-схемы с виртуальным IP, двумя балансировщиками и backend-приложениями.

## Архитектура

```text
Client
  |
  v
VIP 172.30.0.100
  |
  +--> lb1: HAProxy + Keepalived MASTER
  |
  +--> lb2: HAProxy + Keepalived BACKUP
          |
          v
       app1 / app2
```

## Что демонстрирует

* HAProxy как балансировщик
* Keepalived как механизм failover
* VIP — Virtual IP
* MASTER / BACKUP роли
* Health checks backend-сервисов
* Failover при падении основного балансировщика

## Запуск

```bash
docker compose up -d --build
```

## Проверка VIP

Запрос через test client:

```bash
docker exec -it keepalived-client-1 curl http://172.30.0.100
```

Несколько запросов:

```bash
docker exec -it keepalived-client-1 sh -c 'for i in $(seq 1 10); do curl -s http://172.30.0.100; echo; done'
```

Ожидаемый результат:

```json
{"instance":"app1"}
{"instance":"app2"}
{"instance":"app1"}
{"instance":"app2"}
```

## Проверить где находится VIP

```bash
docker exec -it lb1 ip addr show eth0
docker exec -it lb2 ip addr show eth0
```

VIP должен быть только на одном балансировщике:

```text
172.30.0.100/24
```

## Проверка failover

Остановить master-балансировщик:

```bash
docker stop lb1
```

Проверить, что VIP переехал на backup:

```bash
docker exec -it lb2 ip addr show eth0
```

Проверить, что сервис продолжает отвечать:

```bash
docker exec -it keepalived-client-1 curl http://172.30.0.100
```

## Что происходит внутри

### HAProxy

Принимает HTTP-запросы и балансирует их между backend-сервисами:

```text
app1
app2
```

### Keepalived

Держит виртуальный IP.

Если master недоступен, backup забирает VIP себе.

### VIP

Клиент ходит не на конкретный балансировщик, а на общий IP:

```text
172.30.0.100
```

Это позволяет пережить падение одного балансировщика.

## Полезные команды

Логи master:

```bash
docker logs lb1
```

Логи backup:

```bash
docker logs lb2
```

Список контейнеров:

```bash
docker ps
```

Остановить master:

```bash
docker stop lb1
```

Вернуть master:

```bash
docker start lb1
```

Проверить доступность:

```bash
docker exec -it keepalived-client-1 curl http://172.30.0.100
```

## Важный нюанс для WSL

Если проект лежит в `/mnt/c/...`, файлы могут монтироваться с правами `777`.

Keepalived может ругаться:

```text
Configuration file is not a regular non-executable file - skipping
```

Решение: монтировать конфиг в `/tmp`, а внутри контейнера копировать его в `/etc/keepalived/keepalived.conf` и делать:

```bash
chmod 644 /etc/keepalived/keepalived.conf
```

## Основная идея

Связка `HAProxy + Keepalived` позволяет сделать отказоустойчивую точку входа:

```text
HAProxy = балансировка трафика
Keepalived = failover виртуального IP
VIP = единая точка входа для клиентов
```
