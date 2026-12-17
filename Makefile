.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara1030 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara1030 demo

grafico:
	./bin/ara1030 grafico assets/grafico.svg

serve:
	./bin/ara1030 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara1030 grafico /tmp/grafico-1030.svg
	diff assets/grafico.svg /tmp/grafico-1030.svg
	./bin/ara1030 demo > /dev/null
	./bin/ara1030 monitorar exemplo/contagens-exemplo.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
