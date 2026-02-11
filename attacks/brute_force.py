import string
import itertools
from utils.hash_utils import compare_hash

def brute_force_attack(target_hash, algorithm, max_length=4):
    characters = string.ascii_lowercase + string.digits

    for length in range(1, max_length + 1):
        for attempt in itertools.product(characters, repeat=length):
            candidate = ''.join(attempt)
            if compare_hash(candidate, target_hash, algorithm):
                return candidate

    return None
