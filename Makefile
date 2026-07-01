.PHONY: dev test docker-build docker-run k8s-apply k8s-delete terraform-plan

IMAGE ?= relay:local

dev:
	docker compose up --build

test:
	python -m pip install -r app/requirements.txt
	pytest

docker-build:
	docker build -t $(IMAGE) app

docker-run: docker-build
	docker run --rm -p 8000:8000 --env-file .env.example $(IMAGE)

k8s-apply:
	kubectl apply -f infra/k8s/

k8s-delete:
	kubectl delete -f infra/k8s/

terraform-plan:
	cd infra/terraform && terraform init -backend=false && terraform plan
