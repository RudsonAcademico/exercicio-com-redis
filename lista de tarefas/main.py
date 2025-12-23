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

class Usuario:
    def __init__(self, user_id, email, nome, senha):
        self.user_id = user_id
        self.email = email
        self.nome = nome
        self.senha = senha

    def salvar(self):
        r.hset(
            f"user:{self.user_id}",
            mapping={
                "email": self.email,
                "nome": self.nome,
                "senha": self.senha,
            },
        )

    @staticmethod
    def buscar(user_id):
        dados = r.hgetall(f"user:{user_id}")
        if not dados:
            return None
        return Usuario(
            user_id,
            dados.get("email"),
            dados.get("nome"),
            dados.get("senha"),
        )

def adicionar_tarefa(user_id, tarefa):
    r.rpush(f"user:{user_id}:tarefas", tarefa)

def listar_tarefas(user_id):
    return r.lrange(f"user:{user_id}:tarefas", 0, -1)

def remover_tarefa(user_id, tarefa):
    r.lrem(f"user:{user_id}:tarefas", 1, tarefa)

def limpar_tarefas(user_id):
    r.delete(f"user:{user_id}:tarefas")

if __name__ == "__main__":
    usuario = Usuario(1, "rudson@email.com", "Rudson", "123456")
    usuario.salvar()

    usuario_buscado = Usuario.buscar(1)
    print(usuario_buscado.nome)

    limpar_tarefas(1)
    adicionar_tarefa(1, "Fazer Atividade de Redis")
    adicionar_tarefa(1, "Fazer Atividade do MongoDB")
    adicionar_tarefa(1, "Iniciar o Projeto FilaZera")

    print(listar_tarefas(1))

    remover_tarefa(1, "Fazer Atividade de Redis")
    print(listar_tarefas(1))