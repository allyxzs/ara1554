.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1554 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1554 demo
grafico:
	./bin/ara1554 grafico assets/grafico.svg
serve:
	./bin/ara1554 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1554 grafico /tmp/ara1554-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1554-grafico-check.svg
	./bin/ara1554 demo > /dev/null
	./bin/ara1554 track exemplo/bills.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
