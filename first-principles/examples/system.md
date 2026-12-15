# Example: system

Shows: how to break down a system with many parts. Target: the TLS handshake.
Use this file when the target has many parts that talk to each other.
For a system, name each part. Then show the flow in order. Then explain each hard step.

---

## The TLS handshake in one line
The TLS handshake lets two computers agree on a secret key over an open network. The server proves who it is.

## Why it exists
Anyone on the network can read your messages. You need to hide them.
You also need to know that the server is the real one.
You cannot send a key first. Anyone could copy it. The handshake solves this.

## The atoms
- **Client:** the computer that starts the connection. Example: your browser.
- **Server:** the computer that answers. Example: a bank website.
- **Key:** a secret number. It locks and unlocks data.
- **Encryption:** turning data into unreadable data, with a key.
- **Certificate:** a file. It states "this public key belongs to this website". A trusted authority signs it.
- **Signature:** a number that proves who wrote a message. Only the signer can make it.
- **Modulo (mod):** the remainder after division. 17 mod 5 = 2.

## Build-up

**Part 1: the problem.**
The client and the server must get the same secret key. They cannot send it. They can only send public messages.

**Part 2: the idea.**
Each side makes a private number. Each side sends a public number made from it. Both sides combine their private number with the other side's public number. They get the same secret. An observer cannot.

**Part 3: the math.**

```
shared secret = g^(a × b) mod p
```

| Symbol | Name | Kind | Meaning |
|---|---|---|---|
| p | prime | constant | A large prime number. Both sides know it. |
| g | generator | constant | A fixed number. Both sides know it. |
| a | client private | variable | The client's private number. Only the client knows it. |
| b | server private | variable | The server's private number. Only the server knows it. |
| A | client public | variable | g^a mod p. The client sends it. |
| B | server public | variable | g^b mod p. The server sends it. |
| mod | modulo | operator | The remainder after division. |
| ^ | power | operator | Multiply a number by itself a set number of times. |

**Worked example (small numbers):** p = 23, g = 5.
- The client picks a = 6. It sends A = 5⁶ mod 23 = 15,625 mod 23 = 8.
- The server picks b = 15. It sends B = 5¹⁵ mod 23 = 19.
- The client computes B^a mod p = 19⁶ mod 23 = 2.
- The server computes A^b mod p = 8¹⁵ mod 23 = 2.

Both sides get 2. An observer sees only p = 23, g = 5, A = 8, B = 19. To find the secret, the observer must find a or b.
With small numbers, this is easy. With a 256-bit number, it takes too long to be possible.

**Real use:** TLS 1.3 usually uses a curve method (X25519), not the mod method above. The idea is the same.

**Part 4: the flow (TLS 1.3).**

| Step | From | Message | What it does |
|---|---|---|---|
| 1 | Client | ClientHello | Sends the client's public number. Lists the ciphers it supports. |
| 2 | Server | ServerHello | Sends the server's public number. Picks a cipher. |
| 3 | Both | (compute) | Each side computes the shared secret. Each side derives keys from it. |
| 4 | Server | Certificate | Sends the certificate. This is now encrypted. |
| 5 | Server | CertificateVerify | Signs the handshake. This proves it owns the certificate. |
| 6 | Server | Finished | Confirms the handshake was not changed. |
| 7 | Client | Finished | Confirms the same. Data now flows, encrypted. |

**Part 5: why the certificate matters.**
Steps 1 to 3 give a secret. But the secret could be shared with an attacker who pretends to be the server.
The certificate fixes this. A trusted authority signed it. The browser has a list of trusted authorities. If the signature is not valid, the browser stops the connection.

## Edges and failure
- The certificate is expired: the browser shows a warning.
- The certificate names a different website: the browser shows a warning.
- An attacker changes a message in transit: the Finished messages do not match. The handshake fails.

## Common mistake
Thinking that TLS hides who you talk to. It hides the content. The network can still see the server's address.

## Non-example
Sending the key in the first message is not a safe handshake. Anyone on the network can copy it.

## Check yourself
1. Who knows a? *(Only the client.)*
2. What does the observer see? *(p, g, A, and B. Not a or b.)*
3. What stops an attacker from pretending to be the server? *(The certificate and the signature.)*

## Next
Public-key signatures. They are how the certificate proves who made it.