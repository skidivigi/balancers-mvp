#!/bin/bash
set -e

mkdir /etc/keepalived
cp /tmp/keepalived.conf /etc/keepalived/keepalived.conf
chmod 644 /etc/keepalived/keepalived.conf

haproxy -f /etc/haproxy/haproxy.cfg &

keepalived --dont-fork --log-console --log-detail