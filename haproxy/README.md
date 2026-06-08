# HAProxy MVP

Небольшой проект для изучения базовой балансировки нагрузки через HAProxy.

## Архитектура

```text
Client
   |
   v
HAProxy
   |
   +----> App-1
   |
   +----> App-2
```

## Что демонстрирует

* Reverse Proxy
* Load Balancing
* Round Robin
* Health Checks
* Failover Backend
* HAProxy Stats

## Запуск

```bash
docker compose up -d --build
```

---

## Проверка балансировки

Выполнить несколько запросов:

```bash
curl http://localhost:8080
```

Ответы будут чередоваться:

```json
{"instance":"app1"}
```

```json
{"instance":"app2"}
```

---

## Проверка Health Check

Остановить один backend:

```bash
docker compose stop haproxy-app1-1
```

После этого запросы:

```bash
curl http://localhost:8080
```

будут обслуживаться только:

```json
{"instance":"app2"}
```

HAProxy автоматически исключит недоступный backend из балансировки.

---

## Web UI

Открыть:

```text
http://localhost:8404/stats
```

В интерфейсе можно увидеть:

* backend-сервисы
* статус health-check
* количество запросов
* текущие соединения
* состояние балансировщика

---

## Используемые настройки

### Балансировка

```cfg
balance roundrobin
```

Запросы распределяются по очереди между backend-серверами.

---

### Проверка доступности

```cfg
option httpchk GET /health
```

HAProxy периодически проверяет endpoint:

```text
/health
```

и исключает недоступные узлы.

---

## Что изучили

* frontend
* backend
* reverse proxy
* round robin
* health checks
* backend failover
* статистика HAProxy

## Основная идея

HAProxy принимает весь входящий трафик и распределяет его между несколькими экземплярами приложения. Если один из экземпляров становится недоступен, трафик автоматически перенаправляется на оставшиеся рабочие узлы.
