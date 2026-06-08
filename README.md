# Balancers MVP

Коллекция небольших практических проектов для изучения балансировки нагрузки и отказоустойчивости.

---

# Цель

Разобрать на практике:

* Load Balancing
* Reverse Proxy
* Health Checks
* High Availability
* Virtual IP
* VRRP
* Failover

---

# Структура репозитория

```text
balancers-mvp/

├── haproxy/
└── keepalived/
```

---

# HAProxy MVP

Изучение базовой балансировки нагрузки.

## Архитектура

```text
Client
   |
   v
HAProxy
   |
   +--> App-1
   |
   +--> App-2
```

---

## Что демонстрирует

### Reverse Proxy

Все запросы проходят через одну точку входа.

---

### Load Balancing

Распределение запросов между несколькими экземплярами приложения.

---

### Round Robin

Запросы распределяются по очереди:

```text
req1 -> app1

req2 -> app2

req3 -> app1

req4 -> app2
```

---

### Health Checks

HAProxy проверяет:

```text
/health
```

---

Если backend недоступен:

```text
app1 ❌

app2 ✅
```

он автоматически исключается из балансировки.

---

## Что изучили

* frontend
* backend
* reverse proxy
* round robin
* health checks
* backend failover

---

# Keepalived MVP

Изучение отказоустойчивости балансировщиков.

---

## Проблема

Что будет если упадет сам HAProxy?

```text
Client
   |
   v
HAProxy ❌
```

Сервис становится недоступен.

---

## Решение

Использовать два балансировщика.

```text
             VIP
              |
      +-------+-------+
      |               |
      v               v

 HAProxy-1      HAProxy-2

  MASTER         BACKUP
```

---

## VIP

Virtual IP.

Единая точка входа для клиентов.

Например:

```text
172.30.0.100
```

---

Клиенты всегда работают только с этим адресом.

---

## VRRP

Virtual Router Redundancy Protocol.

Используется для выбора:

```text
MASTER
BACKUP
```

---

MASTER периодически сообщает:

```text
Я жив
```

---

Если сообщения исчезают:

```text
MASTER умер
```

---

BACKUP становится новым MASTER.

---

## Failover

Последовательность переключения:

```text
MASTER умер
```

↓

```text
BACKUP перестал получать VRRP
```

↓

```text
BACKUP поднимает VIP
```

↓

```text
Клиенты продолжают работать
```

---

## Gratuitous ARP

После смены владельца VIP рассылается:

```text
VIP теперь находится на новом MAC
```

---

Это позволяет устройствам быстро обновить ARP-кеш.

---

# Multicast VRRP

Классический режим работы.

MASTER отправляет объявления на:

```text
224.0.0.18
```

---

Все участники группы получают эти сообщения.

---

Плюсы:

* простая настройка
* легко добавлять новые узлы

Минусы:

* часто не работает в Docker
* часто запрещен в облаках

---

# Unicast VRRP

Узлы общаются напрямую.

Пример:

```text
lb1 <----> lb2
```

---

Конфигурация:

```cfg
unicast_peer {
    10.0.0.2
}
```

---

Плюсы:

* работает в Docker
* работает в облаках

Минусы:

* нужно вручную перечислять все узлы

---

# Что показали MVP

## HAProxy

```text
Балансировка нагрузки
+
Health Checks
+
Failover Backend
```

---

## Keepalived

```text
VIP
+
VRRP
+
Failover Balancer
```

---

# Итог

### HAProxy

Отвечает за:

```text
Куда отправить запрос
```

---

### Keepalived

Отвечает за:

```text
Кто сейчас владеет VIP
```

---

### Вместе

Получаем отказоустойчивую точку входа:

```text
Client
   |
   v
 VIP
   |
   v
Active HAProxy
   |
   v
Applications
```

Даже при падении одного балансировщика сервис остается доступным.
