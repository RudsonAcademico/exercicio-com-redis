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

class Jogador:
    def __init__(self, jogador_id, nome):
        self.jogador_id = jogador_id
        self.nome = nome

    def salvar(self):
        r.hset(
            f"jogador:{self.jogador_id}",
            mapping={"nome": self.nome},
        )

    @staticmethod
    def buscar(jogador_id):
        dados = r.hgetall(f"jogador:{jogador_id}")
        if not dados:
            return None
        return Jogador(jogador_id, dados.get("nome"))


class Leaderboard:
    def __init__(self, nome):
        self.chave = f"leaderboard:{nome}"

    def definir_pontuacao(self, jogador_id, pontos):
        r.zadd(self.chave, {jogador_id: pontos})

    def atualizar_pontuacao(self, jogador_id, pontos):
        r.zincrby(self.chave, pontos, jogador_id)

    def top(self, n=5):
        return r.zrevrange(self.chave, 0, n - 1, withscores=True)

    def posicao(self, jogador_id):
        rank = r.zrevrank(self.chave, jogador_id)
        return None if rank is None else rank + 1

if __name__ == "__main__":
    jogador1 = Jogador("1", "Rudson")
    jogador2 = Jogador("2", "Mamede")
    jogador3 = Jogador("3", "Paulo")

    jogador1.salvar()
    jogador2.salvar()
    jogador3.salvar()

    leaderboard = Leaderboard("Game")

    leaderboard.definir_pontuacao("1", 900)
    leaderboard.definir_pontuacao("2", 1200)
    leaderboard.definir_pontuacao("3", 1500)

    top5 = leaderboard.top()

    for pos, (jogador_id, pontos) in enumerate(top5, start=1):
        jogador = Jogador.buscar(jogador_id)
        print(f"{pos}º - {jogador.nome} | {int(pontos)} pts")
    
    leaderboard.atualizar_pontuacao("1", 500)
    top5 = leaderboard.top()

    for pos, (jogador_id, pontos) in enumerate(top5, start=1):
        jogador = Jogador.buscar(jogador_id)
        print(f"{pos}º - {jogador.nome} | {int(pontos)} pts")