.PHONY: all clean


targets = solution-checks-5 solution-mask-5 \
		  solution-checks-6 solution-mask-6

all: $(targets)

clean:
	-rm $(targets)

solution-checks-5: solution.c
	$(CC) -DPREFIX_LEN=5 -Wall -O3 -o $@ $^ -lm -lmd

solution-mask-5: solution.c
	$(CC) -DPREFIX_LEN=5 -DUSE_MASK -Wall -O3 -o $@ $^ -lm -lmd

solution-checks-6: solution.c
	$(CC) -DPREFIX_LEN=6 -Wall -O3 -o $@ $^ -lm -lmd

solution-mask-6: solution.c
	$(CC) -DPREFIX_LEN=6 -DUSE_MASK -Wall -O3 -o $@ $^ -lm -lmd

