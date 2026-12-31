.PHONY: check test

# make check DOCKER=1 runs Python and Node.js in their official images.
check: test
	python3 tools/check.py $(if $(DOCKER),--docker,)

test:
	python3 -m unittest discover -s tests
