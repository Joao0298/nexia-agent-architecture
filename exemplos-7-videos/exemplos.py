# 7 exemplos originais NexIA, um por vídeo estudado. Sem API, sem dado real.
import hashlib

def ex1_multiagente_hospital():
    # leitor nunca envia; gate decide; idempotência bloqueia duplicado
    sent={}
    def send(text, approved):
        if not approved: return "waiting_gate"
        k=hashlib.sha256(text.encode()).hexdigest()
        if k in sent: return "duplicate_blocked"
        sent[k]=text; return "sent"
    return [send("ola",False), send("ola",True), send("ola",True)]

def ex2_trace_falha():
    log=[]
    def step(name, fn):
        try:
            r=fn(); log.append((name,"ok",r)); return r
        except Exception as e:
            log.append((name,"erro",str(e))); raise
    try: step("classificar", lambda: 1/0)
    except ZeroDivisionError: pass
    return log

def ex3_harness():
    cases=[("agendar consulta","schedule"),("preço?","info")]
    def agent(t): return "schedule" if "agendar" in t else "info"
    return [(t, agent(t)==exp) for t,exp in cases]

def ex4_arquitetura_agente():
    tools={"ler":"so_le","rascunho":"desfaz","enviar":"nao_desfaz"}
    return {k:("gate" if v=="nao_desfaz" else "livre_com_log") for k,v in tools.items()}

def ex5_confiavel():
    def run(retries=2):
        attempts=0
        while attempts<=retries:
            attempts+=1
            if attempts==2: return {"status":"ok","attempts":attempts}
        return {"status":"falhou","attempts":attempts}
    return run()

def ex6_rag():
    docs=[("gate humano protege envio",),("idempotencia evita duplicar",),("receita de bolo",)]
    q="evita duplicar envio"
    scored=sorted(docs, key=lambda d:-len(set(q.split())&set(d[0].split())))
    return scored[0][0]

def ex7_tempo_real():
    # fila simples com prioridade, estilo dispatch
    fila=[(2,"normal"),(1,"urgente"),(3,"baixa")]
    return [x[1] for x in sorted(fila)]

if __name__=="__main__":
    for i,f in enumerate([ex1_multiagente_hospital,ex2_trace_falha,ex3_harness,ex4_arquitetura_agente,ex5_confiavel,ex6_rag,ex7_tempo_real],1):
        print(i, f.__name__, f())
