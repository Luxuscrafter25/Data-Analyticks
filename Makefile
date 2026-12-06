install:
	python -m pip install -r requirements.txt

run:
	python run.py

test:
	pytest -q

docker:
	docker compose up --build
