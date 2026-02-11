from utils.hash_utils import compare_hash

def dictionary_attack(target_hash, algorithm, wordlist_path):
    try:
        with open(wordlist_path, "r", encoding="utf-8") as file:
            for word in file:
                candidate = word.strip()
                if compare_hash(candidate, target_hash, algorithm):
                    return candidate
    except FileNotFoundError:
        return None

    return None
