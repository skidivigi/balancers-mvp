FROM alpine:3.20

RUN apk add --no-cache haproxy keepalived bash

COPY haproxy.cfg /etc/haproxy/haproxy.cfg
COPY start.sh /start.sh

RUN chmod +x /start.sh

CMD ["/start.sh"]