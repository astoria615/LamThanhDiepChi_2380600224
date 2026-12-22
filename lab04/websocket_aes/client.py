import asyncio
import base64
import json

import tornado.websocket
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import unpad


async def main():
    connection = await tornado.websocket.websocket_connect("ws://127.0.0.1:8889/aes/")
    rsa_key = RSA.generate(2048)
    await connection.write_message(rsa_key.publickey().export_key().decode())
    reply = json.loads(await connection.read_message())
    key = PKCS1_OAEP.new(rsa_key).decrypt(base64.b64decode(reply["key"]))
    while True:
        message = await asyncio.to_thread(input, "Enter message ('exit' to quit): ")
        if message == "exit":
            break
        await connection.write_message(message)
        response = await connection.read_message()
        if response is None:
            print("Disconnected")
            break
        data = json.loads(response)
        cipher = AES.new(key, AES.MODE_CBC, base64.b64decode(data["iv"]))
        plaintext = unpad(cipher.decrypt(base64.b64decode(data["ciphertext"])), AES.block_size)
        print("Ciphertext:", data["ciphertext"])
        print("Decrypted:", plaintext.decode())
    connection.close()


if __name__ == "__main__":
    asyncio.run(main())
