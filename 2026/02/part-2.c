#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>

#include "common.c"

int main() {

	initialize_distances();

	int counts['y'] = {};
	while (1) {
		int c = getchar();
		if (c == EOF) break;
		if (c == '\n') break;
		++counts[c];
	}

	int total_steps = 6 * counts['r'];
	char current = 'r';
	// printf("%c: %i\n", current, counts[current]);
	for (char *steps = "vbgyo"; *steps != '\0'; steps++) {
		// printf("%c: %i\n", *steps, counts[*steps]);
		if (counts[*steps]) {
			// printf("%c → %c: %i\n", current, *steps, distances[current][*steps]);
			total_steps += distances[current][*steps] 
				+ 6 * (counts[*steps] - 1);
			current = *steps;
		}
	}
	printf("%i\n", total_steps);
}
