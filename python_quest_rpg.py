import random

class EstadoBatalha:
    def __init__(self, inimigo_nome, inimigo_hp, inimigo_defesa=0):
        self.vida = 100
        self.mana = 120
        self.inimigo_nome = inimigo_nome
        self.inimigo_hp = inimigo_hp
        self.inimigo_max_hp = inimigo_hp
        self.inimigo_defesa = inimigo_defesa
        self.escudo = 0
        self.queimadura = 0
        self.congelado = False
        self.combo = 0
        self.grimorio = {}

    def gastar_mana(self, custo):
        if self.mana < custo:
            raise ValueError(f"Mana insuficiente! Precisa de {custo}, você tem {self.mana}.")
        self.mana -= custo

def criar_api_magia(estado):
    def invocar(texto):
        """Equivalente mágico ao print(): cria eco arcano e causa dano leve."""
        estado.gastar_mana(4)
        estado.combo += 1
        dano = 6 + min(estado.combo * 2, 14)
        estado.inimigo_hp = max(0, estado.inimigo_hp - dano)
        print(f"  ✨ [ECO] '{texto}' materializou-se! (-{dano} HP | Combo x{estado.combo})")
        return dano

    def bola_de_fogo(poder=25):
        """Dano alto que atravessa parte da defesa e aplica queimadura."""
        poder = max(1, min(int(poder), 80))
        custo = int(poder * 0.65)
        estado.gastar_mana(custo)
        dano = max(5, poder - estado.inimigo_defesa // 2)
        estado.inimigo_hp = max(0, estado.inimigo_hp - dano)
        estado.queimadura += 2
        estado.combo += 1
        print(f"  🔥 Bola de Fogo ({poder})! -{dano} HP e +2 turnos de queimadura.")
        return dano

    def raio_arcano(multiplicador=1.0):
        """Dano crítico que escala diretamente com o combo acumulado."""
        custo = 16
        estado.gastar_mana(custo)
        base = 14 + estado.combo * 7
        dano = int(base * float(multiplicador))
        if estado.congelado:
            dano = int(dano * 1.6)
            estado.congelado = False
            print("  ❄️⚡ REAÇÃO DE CHOQUE TÉRMICO! Dano multiplicado em 1.6x!")
        estado.inimigo_hp = max(0, estado.inimigo_hp - dano)
        estado.combo += 1
        print(f"  ⚡ Raio Arcano atingiu {estado.inimigo_nome}! (-{dano} HP)")
        return dano

    def congelar():
        """Congela o inimigo (impede o próximo ataque e amplifica raio_arcano)."""
        estado.gastar_mana(18)
        estado.congelado = True
        print(f"  ❄️ {estado.inimigo_nome} foi congelado!")

    def barreira(valor=20):
        """Cria escudo para absorver o próximo ataque inimigo."""
        valor = max(1, min(int(valor), 60))
        estado.gastar_mana(int(valor * 0.5))
        estado.escudo += valor
        print(f"  🛡️ Escudo arcano reforçado em +{valor} (total: {estado.escudo}).")

    def drenar(qtd=15):
        """Rouba vida do inimigo e recupera parte da sua mana."""
        qtd = max(1, min(int(qtd), 40))
        estado.gastar_mana(14)
        real = min(qtd, estado.inimigo_hp)
        estado.inimigo_hp -= real
        estado.vida = min(100, estado.vida + real)
        estado.mana = min(150, estado.mana + real // 2)
        print(f"  🩸 Drenou {real} de vida e recuperou {real // 2} de mana.")
        return real

    def salvar_magia(nome, funcao):
        """Registra uma função def criada por você no grimório permanente."""
        if not callable(funcao):
            raise TypeError("Passe uma função criada com 'def' para salvar_magia().")
        estado.grimorio[nome] = funcao
        print(f"  📖 Magia '{nome}' gravada no grimório!")

    return {
        "print": invocar,
        "bola_de_fogo": bola_de_fogo,
        "raio_arcano": raio_arcano,
        "congelar": congelar,
        "barreira": barreira,
        "drenar": drenar,
        "salvar_magia": salvar_magia,
        "range": range,
        "len": len,
        "sum": sum,
        "min": min,
        "max": max,
        "abs": abs,
        "int": int,
        "float": float,
        "str": str,
        "list": list,
        "dict": dict,
        "True": True,
        "False": False,
        "None": None,
    }

def ler_feitico():
    print("\nDigite seu código Python (digite 'fim' ou dê 2 Enters vazios para conjurar | 'sair' encerra):")
    linhas = []
    vazias_seguidas = 0
    while True:
        prefixo = ">>> " if not linhas else "... "
        linha = input(prefixo)
        if not linhas and linha.strip().lower() == "sair":
            return None
        if linha.strip().lower() == "fim":
            break
        if linha == "":
            vazias_seguidas += 1
            if vazias_seguidas >= 2:
                break
            linhas.append("")
        else:
            vazias_seguidas = 0
            linhas.append(linha)
    return "\n".join(linhas).strip()

def jogar():
    fases = [
        ("Slime de Sintaxe", 95, 2, 12),
        ("Golem de Loop Infinito", 180, 10, 20),
        ("Guardião do IF Ancestral", 320, 16, 28),
    ]

    print("🐍 PYTHON QUEST RPG — ARENA DE MAGIA POR CÓDIGO")
    print("Comandos: print(), bola_de_fogo(n), raio_arcano(m), congelar(), barreira(n), drenar(n), salvar_magia(nome, fn)")
    print("Variáveis vivas no contexto: vida, mana, inimigo_hp, escudo, combo")

    grimorio_persistente = {}

    for indice, (nome, hp, defesa, ataque_base) in enumerate(fases, start=1):
        estado = EstadoBatalha(nome, hp, defesa)
        estado.grimorio.update(grimorio_persistente)
        api = criar_api_magia(estado)

        print(f"\n=== FASE {indice}: {nome} (HP: {hp} | Defesa: {defesa}) ===")

        while estado.inimigo_hp > 0 and estado.vida > 0:
            estado.combo = 0
            print(
                f"\n[Você] HP: {estado.vida} | Mana: {estado.mana} | Escudo: {estado.escudo}   "
                f"vs   [{nome}] HP: {estado.inimigo_hp}/{estado.inimigo_max_hp}"
            )

            codigo = ler_feitico()
            if codigo is None:
                print("Saindo da arena...")
                return
            if not codigo.strip():
                continue

            ambiente = dict(api)
            ambiente.update(estado.grimorio)
            ambiente.update(
                {
                    "vida": estado.vida,
                    "mana": estado.mana,
                    "inimigo_hp": estado.inimigo_hp,
                    "escudo": estado.escudo,
                    "combo": estado.combo,
                }
            )
            ambiente["__builtins__"] = {}

            try:
                exec(codigo, ambiente)
                for chave, valor in ambiente.items():
                    if chave not in api and chave != "__builtins__" and callable(valor):
                        estado.grimorio[chave] = valor
            except Exception as erro:
                print(f"  ⚠️ Erro de conjuração ({type(erro).__name__}): {erro}")

            grimorio_persistente.update(estado.grimorio)

            if estado.queimadura > 0 and estado.inimigo_hp > 0:
                estado.inimigo_hp = max(0, estado.inimigo_hp - 10)
                estado.queimadura -= 1
                print(f"  🔥 Queimadura contínua causou 10 de dano! (restam {estado.queimadura} turnos)")

            if estado.inimigo_hp <= 0:
                print(f"\n🏆 {nome} derrotado!")
                break

            if estado.congelado:
                print(f"  ❄️ {nome} perdeu o turno congelado!")
                estado.congelado = False
            else:
                dano_inimigo = ataque_base + random.randint(-3, 5)
                absorvido = min(estado.escudo, dano_inimigo)
                estado.escudo -= absorvido
                restante = dano_inimigo - absorvido
                estado.vida = max(0, estado.vida - restante)
                print(
                    f"  👹 {nome} atacou! ({absorvido} bloqueado pelo escudo, -{restante} HP)"
                )

            estado.mana = min(150, estado.mana + 22)

        if estado.vida <= 0:
            print("\n💀 Você caiu em combate! Rode novamente para testar novas builds.")
            return

    print("\n🎉 VITÓRIA SUPREMA! Você dominou a Arena de Magia por Código!")

if __name__ == "__main__":
    jogar()
