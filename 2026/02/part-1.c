#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include <stddef.h>

#include "common.c"

int main() {
	initialize_distances();


	uint8_t current_location = 'r';
	int steps_taken = 0;
	while (1) {
		int instruction_ = getchar();
		if (instruction_ == EOF) {
			break;
		}
		// printf("(%i) %c → %c\n", steps_taken, current_location, instruction_);
		uint8_t instruction = instruction_ /* - 'a' */;
		steps_taken += distances[current_location][instruction];
		current_location = instruction;
	}

	printf("%i\n", steps_taken);
}
