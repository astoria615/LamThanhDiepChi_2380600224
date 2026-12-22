import asyncio
import base64
import json

import tornado.web
import tornado.websocket
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad


def encode(data):
    return base64.b64encode(data).decode()


class AESHandler(tornado.websocket.WebSocketHandler):
    def open(self):
        self.key = None

    def on_message(self, message):
        if self.key is None:
            try:
                public_key = RSA.import_key(message)
                self.key = get_random_bytes(16)
                wrapped = PKCS1_OAEP.new(public_key).encrypt(self.key)
            except ValueError:
                self.close()
                return
            self.write_message(json.dumps({"key": encode(wrapped)}))
            return
        cipher = AES.new(self.key, AES.MODE_CBC)
        ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
        print(f"Encrypted: {message}")
        self.write_message(json.dumps({"iv": encode(cipher.iv), "ciphertext": encode(ciphertext)}))


async def main():
    tornado.web.Application([(r"/aes/", AESHandler)]).listen(8889, address="127.0.0.1")
    print("Server listening on ws://127.0.0.1:8889/aes/")
    await asyncio.Event().wait()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
