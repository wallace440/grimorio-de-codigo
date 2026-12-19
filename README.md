TorkenStudio: Grimório de Código

RPG de batalha em turnos no terminal em que você escreve Python de verdade para conjurar feitiços, encadear combos elementais e salvar suas próprias funções em um grimório persistente entre fases.
Desenvolvido por @TorkenStudio.

O que tem no projeto

• python_quest_rpg.py: arena em terminal com três fases (Slime de Sintaxe, Golem de Loop Infinito e Guardião do IF Ancestral), gerenciamento de HP, mana, escudo, queimadura e congelamento.
• python_quest.html: protótipo web inicial em HTML/JavaScript com validação por fases até o Guardião do IF.

Como rodar no computador

1. Tenha o Python 3 instalado.
2. Baixe este repositório e abra a pasta no terminal (ou no VS Code).
3. Execute:
bash
python python_quest_rpg.py
Use o código com cuidado.
4. Digite uma ou mais linhas de código Python no prompt >>>  e termine com fim (ou dois Enter vazios) para conjurar.

Magias e variáveis disponíveis na batalha

• Magias: print(texto), bola_de_fogo(poder), raio_arcano(multiplicador), congelar(), barreira(valor), drenar(qtd) e salvar_magia(nome, funcao).
• Variáveis de estado: vida, mana, inimigo_hp, escudo e combo.

Exemplo de feitiço salvo no grimório

python
def supernova():
    for _ in range(3):
        print("Fragmento estelar")
    bola_de_fogo(40)
    congelar()
    raio_arcano(1.8)

salvar_magia("supernova", supernova)
supernova()
Use o código com cuidado.
