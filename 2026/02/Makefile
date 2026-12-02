all: part-1 part-2

%: %.c
	$(CC) -Wall -pedantic -Wno-char-subscripts -std=c2x -o $@ $^ -ggdb
