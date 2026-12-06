NASM ?= nasm
.PHONY: all
all: build/hello.bin
build/hello.bin: examples/hello.asm syscalls.inc
	mkdir -p build
	$(NASM) -I ./ -f bin -o $@ $<
