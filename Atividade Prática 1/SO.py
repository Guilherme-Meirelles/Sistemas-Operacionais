from multiprocessing import Process, Pipe
import time
import random

inicio = time.time()

def produtor(conn):
    
    for i in range(3):
        
        send_start = time.time()
        print(f"[{send_start - inicio:.4f} s] Produtor iniciou a produção do item {i} \n")
        time.sleep(random.uniform(1,2)) #time.sleep(random.uniform(3,4))
        send_end = time.time()
        print(f"[{send_end - inicio:.4f} s] Produtor finalizou a produção do item {i} \n")
        conn.send(i)
    send_finalizacao = time.time()
    print(f"[{send_finalizacao - inicio:.4f} s] Produtor - Sinal de finalização \n")
    conn.send("fim")
    conn.close()


def consumidor(conn):

    while True:
        produto = conn.recv()
        if produto == "fim":
            recv_finalizacao = time.time()
            print(f"[{recv_finalizacao - inicio:.4f} s] Consumidor - Sinal de finalização\n")
            break
        recv_recepcao = time.time()
        print(f"[{recv_recepcao - inicio:.4f} s] Consumidor - Recebeu produto {produto} \n") 
        time.sleep(random.uniform(1, 2)) #time.sleep(random.uniform(3,4))
        consumiu = time.time()
        print(f"[{consumiu - inicio:.4f} s] Consumidor - Consumiu produto {produto} \n") 

if __name__ == "__main__":
    prod_conn, cons_conn = Pipe()

    proc_prod = Process(target = produtor, args = (prod_conn,))
    proc_cons = Process(target = consumidor, args = (cons_conn,))

    proc_prod.start()
    proc_cons.start()

    proc_prod.join()
    proc_cons.join()
    
    print("Acabou")