# Corretor de Provas Objetivas

Este projeto implementa uma função em Python para corrigir provas objetivas com base em um gabarito.  
Cada questão vale 1 ponto e as alternativas válidas são **A, B, C ou D**.

Caso alguma resposta seja inválida, é levantado um **ValueError** e a correção é interrompida.

---

## Como funciona

A função:

- recebe um gabarito e uma lista de listas com as respostas dos estudantes
- verifica se todas as respostas são válidas
- compara cada resposta com o gabarito
- soma os acertos de cada estudante
- retorna uma lista com as notas

---

## Exemplo de Código

```python
def corrige_prova(gabarito, testes):
    try:
        alternativas_validas = {"A", "B", "C", "D"}

        # Verificação de alternativas
        for estudante in testes:
            for resposta in estudante:
                if resposta not in alternativas_validas:
                    raise ValueError(f"A alternativa '{resposta}' não é uma opção válida.")

    except ValueError as erro:
        print(f"Erro encontrado: {erro}")
        return []

    else:
        # Cálculo das notas
        notas = [
            sum(1 for resp, gab in zip(estudante, gabarito) if resp == gab)
            for estudante in testes
        ]
        return notas

Autor - Callebe Gomes D Sousa

Projeto criado para estudo de:

Python

Estruturas de dados

Tratamento de exceções

Lógica de programação

Sinta-se à vontade para usar ou modificar.