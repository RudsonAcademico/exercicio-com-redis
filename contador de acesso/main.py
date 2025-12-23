"""Basic connection example.
"""

import redis

r = redis.Redis(
    host='redis-10780.c345.samerica-east1-1.gce.cloud.redislabs.com',
    port=10780,
    decode_responses=True,
    username="default",
    password="2UNHr98Vc7jobqgh2K3kznxcNQNJAJCR",
)

success = r.set('foo', 'bar')
# True

result = r.get('foo')
print(result)
# >>> bar

class ContadorDeRecurso:
    def __init__(self, recurso):
        self.chave = f"contador:recurso:{recurso}"

    def incrementar(self):
        return r.incr(self.chave)

    def total(self):
        valor = r.get(self.chave)
        return int(valor) if valor else 0

    def resetar(self):
        r.delete(self.chave)

if __name__ == "__main__":
    home = ContadorDeRecurso("/home")
    login = ContadorDeRecurso("/login")

    home.incrementar()
    home.incrementar()
    login.incrementar()

    print("/home:", home.total())
    print("/login:", login.total())