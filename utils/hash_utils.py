import hashlib

def generate_hash(password, algorithm):
    password = password.encode()

    if algorithm == "md5":
        return hashlib.md5(password).hexdigest()
    elif algorithm == "sha1":
        return hashlib.sha1(password).hexdigest()
    elif algorithm == "sha256":
        return hashlib.sha256(password).hexdigest()
    else:
        raise ValueError("Unsupported hash type")

def compare_hash(candidate, target_hash, algorithm):
    return generate_hash(candidate, algorithm) == target_hash
