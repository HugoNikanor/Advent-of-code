#define WORLD_TEMPLATE "roygbv"

uint8_t distances['y']['y'] = {};

void initialize_distances() {
	const char *world = WORLD_TEMPLATE WORLD_TEMPLATE;

	for (int i = 0; i < strlen(WORLD_TEMPLATE); i++) {
		const char *start = world + i;
		for (int j = 0; j < strlen(WORLD_TEMPLATE); j++) {
			// const char *end = memchr(start + 1, 2 * strlen(WORLD_TEMPLATE), world[j]);
			const char *end = strchr(start + 1, world[j]);
			distances[*start][*end] = end - start;
		}
	}
}


