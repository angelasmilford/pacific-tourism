import hashlib
import math
import re


EMBEDDING_DIMENSIONS = 1536
TOKEN_PATTERN = re.compile(r"[a-z0-9]+")


def local_hash_embedding(text):
    vector = [0.0] * EMBEDDING_DIMENSIONS
    tokens = TOKEN_PATTERN.findall(text.lower())

    for token in tokens:
        digest = hashlib.blake2b(
            token.encode("utf-8"),
            digest_size=8,
        ).digest()

        index = int.from_bytes(digest, "big") % EMBEDDING_DIMENSIONS
        vector[index] += 1.0

    magnitude = math.sqrt(sum(value * value for value in vector))

    if magnitude:
        vector = [value / magnitude for value in vector]

    return vector