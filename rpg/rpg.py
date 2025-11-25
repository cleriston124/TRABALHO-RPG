

import random


class Personagem:
    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    def __str__(self):
        return f"{self.nome} (Vida: {self.vida}, Ataque: {self.ataque})"

    def atacar(self, alvo):
        print(f"{self.nome} atacou {alvo.nome} causando {self.ataque} de dano!")
        alvo.receber_dano(self.ataque)

    def receber_dano(self, dano):
        self.vida -= dano
        if self.vida < 0:
            self.vida = 0
        print(f"{self.nome} agora tem {self.vida} de vida.")

    def esta_vivo(self):
        return self.vida > 0


class Guerreiro(Personagem):
    def __init__(self, nome):
        super().__init__(nome, vida=100, ataque=15)

class Mago(Personagem):
    def __init__(self, nome):
        super().__init__(nome, vida=70, ataque=20)
        self.mana = 100

    def atacar(self, alvo):
        if self.mana >= 10:
            print(f"{self.nome} lançou um feitiço em {alvo.nome}!")
            dano = self.ataque + random.randint(0, 5)
            alvo.receber_dano(dano)
            self.mana -= 10
            print(f"{self.nome} tem {self.mana} de mana agora.")
        else:
            print(f"{self.nome} está sem mana! Ataque fraco!")
            super().atacar(alvo)

class Arqueiro(Personagem):
    def __init__(self, nome):
        super().__init__(nome, vida=80, ataque=12)
        self.precisao = 15

    def atacar(self, alvo):
        acerto = random.randint(1, 20)
        if acerto <= self.precisao:
            print(f"{self.nome} acertou a flecha!")
            super().atacar(alvo)
        else:
            print(f"{self.nome} errou o tiro!")


class Monstro(Personagem):
    def __init__(self, nome):
        super().__init__(nome, vida=50, ataque=10)

def batalha(jogador, inimigo):
    print("\n--- BATALHA COMEÇOU ---")
    while jogador.esta_vivo() and inimigo.esta_vivo():
        jogador.atacar(inimigo)
        if not inimigo.esta_vivo():
            print(f"{inimigo.nome} foi derrotado! {jogador.nome} venceu!")
            break
        inimigo.atacar(jogador)
        if not jogador.esta_vivo():
            print(f"{jogador.nome} foi derrotado! {inimigo.nome} venceu!")
            break


g = Guerreiro("Thoran")
m = Mago("Eldra")
a = Arqueiro("Lina")

goblin = Monstro("Goblin")


print(g)
print(m)
print(a)
print(goblin)

batalha(g, goblin)
