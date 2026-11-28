LUNSO ?= ../lunsoc/build/lunsoc

.PHONY: all test install clean

all: build/lunso

build/lunso: src/main.lunso src/manifest.lunso src/installer.lunso
	mkdir -p build
	$(LUNSO) --build -I $(CURDIR)/src src/main.lunso -o build/lunso

test: all
	python3 tests/run.py

install: all
	mkdir -p $(HOME)/.local/bin
	cp build/lunso $(HOME)/.local/bin/lunso

clean:
	rm -rf build
