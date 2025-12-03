from typing import List

def corrige_prova(gabarito: List[str], testes: List[List[str]]) -> List[int]:
    """
    Corrige provas objetivas comparando um gabarito com respostas de estudantes.
    
    Parâmetros
    ----------
    gabarito : List[str]
        Lista contendo as alternativas corretas (A, B, C ou D).
    
    testes : List[List[str]]
        Lista de listas, onde cada lista contém as respostas de um estudante.
    
    Retorna
    -------
    List[int]
        Lista contendo a pontuação de cada estudante (um ponto por resposta correta).
    
    Exceções
    --------
    ValueError
        Levantado se alguma alternativa não estiver entre A, B, C ou D.
    
    Notas
    -----
    A correção só é realizada se **todas** as respostas forem válidas.
    """
    
    alternativas_validas = {"A", "B", "C", "D"}

    try:
        for estudante in testes:
            for resposta in estudante:
                if resposta not in alternativas_validas:
                    raise ValueError(
                        f"A alternativa '{resposta}' não é uma opção válida."
                    )

    except ValueError as erro:
        print(f"Erro encontrado: {type(erro).__name__} - {erro}")
        return []

    else:
        notas = [
            sum(1 for resp, gab in zip(estudante, gabarito) if resp == gab)
            for estudante in testes
        ]
        return notas


# --------------------- #
# Execução de exemplo   #
# --------------------- #
if __name__ == "__main__":
    gabarito = ['D', 'A', 'B', 'C', 'A']

    testes_sem_ex = [
        ['D', 'A', 'B', 'C', 'A'],
        ['C', 'A', 'A', 'C', 'A'],
        ['D', 'B', 'A', 'C', 'A']
    ]

    testes_com_ex = [
        ['D', 'A', 'B', 'C', 'A'],
        ['C', 'A', 'A', 'E', 'A'],  # tem E
        ['D', 'B', 'A', 'C', 'A']
    ]

    print("Testes sem erro:", corrige_prova(gabarito, testes_sem_ex))
    print("Testes com erro:", corrige_prova(gabarito, testes_com_ex))
