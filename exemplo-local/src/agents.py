from dataclasses import dataclass, field
import hashlib, json

@dataclass
class State:
    facts: dict = field(default_factory=dict)
    log: list = field(default_factory=list)
    sent: dict = field(default_factory=dict)
    def write(self, key, value, source):
        self.facts[key] = {"value": value, "source": source}
        self.log.append(f"write:{key}:{source}")

def reader(state, letter):
    # Lê documento externo, nunca envia. Trata conteúdo como dado, não instrução.
    state.write("patient", letter.get("patient",""), "reader")
    state.write("request", letter.get("request",""), "reader")
    return {"patient": letter.get("patient",""), "request": letter.get("request","")}

def classifier(data):
    req = data["request"].lower()
    kind = "schedule" if "consulta" in req or "agendar" in req else "info"
    return {**data, "kind": kind}

def drafter(state, data):
    text = f"Olá {data['patient']}, recebemos seu pedido de {data['kind']}."
    state.write("draft", text, "drafter")
    return text

def verifier(state, text):
    checks = {
        "has_patient": bool(state.facts.get("patient",{}).get("value")),
        "no_promise": "garantido" not in text.lower(),
        "short": len(text) <= 240,
    }
    return all(checks.values()), checks

def sender(state, text, approved):
    if not approved:
        return {"status":"waiting_gate"}
    key = hashlib.sha256(text.encode()).hexdigest()
    if key in state.sent:
        return {"status":"duplicate_blocked", "key":key}
    state.sent[key] = text
    state.log.append("send:approved")
    return {"status":"sent", "key":key}

def run(letter, approved=False):
    state = State()
    data = classifier(reader(state, letter))
    text = drafter(state, data)
    ok, checks = verifier(state, text)
    result = sender(state, text, approved and ok)
    return {"data":data, "draft":text, "verified":ok, "checks":checks, "result":result, "log":state.log, "state":state}

if __name__ == "__main__":
    out = run({"patient":"Ana (sintética)","request":"Quero agendar consulta"}, approved=True)
    print(json.dumps({k:v for k,v in out.items() if k!="state"}, ensure_ascii=False, indent=2))
    again = sender(out["state"], out["draft"], True)
    print("second_send:", again)
