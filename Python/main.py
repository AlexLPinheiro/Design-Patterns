## Strategy Pattern em Python
from abc import ABC, abstractmethod

# ========================
# Interface para comportamento de voo
# ========================
class FlyBehavior(ABC):
    @abstractmethod
    def fly(self):
        pass

# Classe concreta de voo "normal"
class FlyNormal(FlyBehavior):
    def fly(self):
        print("Estou voando tranquilo")

# Classe concreta de voo "selvagem"
class FlyWild(FlyBehavior):
    def fly(self):
        print("Voo Transversal maluco")

# Classe concreta para pato que não voa
class FlyNoWay(FlyBehavior):
    def fly(self):
        print("Vou voar!!!...Não consigo.")

# ========================
# Interface para comportamento de grasnar
# ========================
class QuackBehavior(ABC):
    @abstractmethod
    def quack(self):
        pass

# Classe concreta de grasnar normal
class QuackNormal(QuackBehavior):
    def quack(self):
        print("quack.")

# Classe concreta de grasnar selvagem
class QuackWild(QuackBehavior):
    def quack(self):
        print("QUEEENKKKK")

# Classe concreta de pato que não faz quack (mas age como um ganso)
class QuackNoWay(QuackBehavior):
    def quack(self):
        print("Olá senhorita, sei que voce esperava que eu fosse fazer 'quack', porém sou apenas um ganso")

# ========================
# Classe principal Duck (pato)
# ========================
class Duck(ABC):
    def __init__(self, fly_behavior: FlyBehavior, quack_behavior: QuackBehavior, name: str):
        self.fly_behavior = fly_behavior  # estratégia de voo
        self.quack_behavior = quack_behavior  # estratégia de grasnar
        self.name = name

    # Delegamos o comportamento para os objetos de estratégia
    def fly(self):
        self.fly_behavior.fly()

    def quack(self):
        self.quack_behavior.quack()

    # Permite trocar o comportamento em tempo de execução
    def set_fly_behavior(self, fb: FlyBehavior):
        self.fly_behavior = fb

    def set_quack_behavior(self, qb: QuackBehavior):
        self.quack_behavior = qb

    def display(self):
        print(f"Sou o pato {self.name}")

# ========================
# Criando instâncias
# ========================


pato1 = Duck(FlyNormal(), QuackNormal(), "Da cidade")
pato2 = Duck(FlyWild(), QuackWild(), "Da selva")
pato3 = Duck(FlyNoWay(), QuackNoWay(), "Castrado")

pato1.display()
pato1.quack()
pato1.fly()

print("\n---\n")


pato2.display()
pato2.quack()
pato2.fly()

print("\n---\n")


pato3.display()
pato3.quack()
pato3.fly()


print("\n>>> Pato 3 ganhou asas!")
pato3.set_fly_behavior(FlyNormal())  
pato3.fly()
