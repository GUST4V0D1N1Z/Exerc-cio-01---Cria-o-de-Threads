import threading  # Importa o módulo threading para trabalhar com threads
import time       # Importa o módulo time para usar time.sleep()

# Função que será executada pela Thread-1
def imprimir_1_a_10():
    # Loop de 1 até 10
    for i in range(1, 11):
        print(f"Thread-1: {i}")   # Imprime o número atual com identificação da thread
        time.sleep(0.5)           # Simula tempo de processamento (meio segundo)

# Função que será executada pela Thread-2
def imprimir_50_a_60():
    # Loop de 50 até 60
    for i in range(50, 61):
        print(f"Thread-2: {i}")   
        time.sleep(0.5)           

# Bloco principal do programa
if __name__ == "__main__":
    # Cria as threads, associando cada uma a sua função
    t1 = threading.Thread(target=imprimir_1_a_10)
    t2 = threading.Thread(target=imprimir_50_a_60)

    # Inicia as duas threads. Elas começam a executar em paralelo.
    t1.start()
    t2.start()

    # Isso garante que o programa principal só termina após as threads terminarem.
    t1.join()
    t2.join()
