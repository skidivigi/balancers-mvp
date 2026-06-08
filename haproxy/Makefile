up:
	docker compose up -d --build

down:
	docker compose down

watch:
	watch docker ps

test:
	curl http://localhost:8080

test-more:
	@for i in $$(seq 1 10); do \
		curl http://localhost:8080 && echo ""; \
	done

test-stop:
	docker stop haproxy-app1-1
	@for i in $$(seq 1 10); do \
		curl http://localhost:8080 && echo ""; \
	done