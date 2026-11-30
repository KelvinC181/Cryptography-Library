import hashlib

class hashing:
    def SHA256(self, message):
        byteMessage = message.encode()
        h = hashlib.sha256()
        h.update(byteMessage)
        return h.digest()


test = hashing()
print(test.SHA256("abc"))