#include <sys/types.h>
#include <md5.h>
#include <math.h>
#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>
#ifdef USE_MASK
#include <string.h>
#endif

#define MAX_SECRET_LEN 10

int main(int argc, char *argv[]) {

	// char *key = "ckczppom";
	for (int arg = 1; arg < argc; arg++) {
		char *key = argv[arg];

		char buf[MAX_SECRET_LEN + (int) ceil(log10(((uint64_t) 1 << 32) - 1))];

		uint8_t digest[MD5_DIGEST_LENGTH];
		uint64_t i = 0;
#ifdef USE_MASK
		uint32_t prefix;
		// later mask bytes are earlier digest bytes
		// each byte is left and right digit
#if PREFIX_LEN == 5
		uint32_t mask = 0xF0FFFF;
#elif PREFIX_LEN == 6
		uint32_t mask = 0xFFFFFF;
#else
#error "Invalid prefix len: " PREFIX_LEN
#endif
#endif
		MD5_CTX ctx;
		for (;; i++) {
			MD5Init(&ctx);
			ssize_t len = sprintf((char *)buf, "%s%"PRIu64, key, i);
			MD5Update(&ctx, (unsigned char*) buf, len);
			MD5Final(digest, &ctx);
#ifdef USE_MASK
			memcpy(&prefix, digest, sizeof prefix);
			if (!(prefix & mask)) {
#else
#if PREFIX_LEN == 5
			if (digest[0] == 0 && digest[1] == 0 && digest[2] >> 4 == 0) {
#elif PREFIX_LEN == 6
			if (digest[0] == 0 && digest[1] == 0 && digest[2] == 0) {
#else
#error "Invalid prefix len: " PREFIX_LEN
#endif
#endif
				break;
			}
		}

		printf("%s\t%" PRIu64 "\t", key, i);
		for (int i = 0; i < MD5_DIGEST_LENGTH; i++) {
			printf("%02x", digest[i]);
		}
		printf("\n");
	}
}

// 000001dbbfa3a5c83a2d506429c7b00e  - 
