def agrupa_listas(lista1, lista2):
    """Agrupa duas listas em uma lista de tuplas.
    Cada tupla contém os elementos correspondentes e sua soma.
    Lança IndexError caso as listas tenham tamanhos diferentes.
    """

    try:
        # Verificar se os tamanhos são iguais
        if len(lista1) != len(lista2):
            raise IndexError("A quantidade de elementos em cada lista é diferente.")

        # Criar lista de tuplas
        resultado = [(a, b, a + b) for a, b in zip(lista1, lista2)]
        return resultado
    
    except Exception as erro:
        print(f"Erro encontrado: {type(erro).__name__} - {erro}")
        return None

    finally:
        print("Execução da função agrupa_listas finalizada.")


lista1 = [4,6,7,9,10,4]
lista2 = [-4,6,8,7,9]
agrupa_listas(lista1, lista2)