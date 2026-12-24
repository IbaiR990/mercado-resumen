"""Calcula los cinco semáforos de «Condiciones para BTC» con las series guardadas en resumen.json.
Uso: python3 scripts/semaforo.py resumen.json --fng 13 --prob-subida 86 --prob-bajada 0
Escribe semaforo, valor y fecha en condiciones.puntos; los textos (situacion, cambia, lectura) se redactan aparte."""
import argparse, json
from datetime import date, timedelta

a = argparse.ArgumentParser()
a.add_argument("archivo"); a.add_argument("--fng", type=int, required=True)
a.add_argument("--prob-subida", type=float, required=True); a.add_argument("--prob-bajada", type=float, default=0)
a = a.parse_args()
d = json.load(open(a.archivo, encoding="utf-8"))
S = d["liquidez"]["series"]


def num(x, dec, signo=False):
    t = f"{x:+,.{dec}f}" if signo else f"{x:,.{dec}f}"
    return t.replace(",", "·").replace(".", ",").replace("·", ".").replace("-", "−")


def dia(f):
    return f"{int(f[8:])}-{'ene feb mar abr may jun jul ago sep oct nov dic'.split()[int(f[5:7]) - 1]}"


def en(s, f):
    v = [x for g, x in s if g <= f]
    if not v:
        raise SystemExit(f"Falta historial hasta {f}")
    return v[-1]


def ult20(s):
    if len(s) < 21:
        raise SystemExit("Hacen falta 21 observaciones")
    return s[-1][1], s[-21][1]


def color(x, u):  # x > 0 favorece a BTC
    return "verde" if x >= u else "rojo" if x <= -u else "ambar"


P = d.setdefault("condiciones", {}).setdefault("puntos", {})
def pon(k, sem, valor, fecha):
    P.setdefault(k, {}).update(semaforo=sem, valor=valor, fecha=fecha)

# 1. Liquidez global (Fed neta + balance del BCE, en dólares): cambio en 4 semanas, umbral 1 %
hoy = S["walcl"][-1][0]; antes = (date.fromisoformat(hoy) - timedelta(days=28)).isoformat()
def total(f):
    fed = (en(S["walcl"], f) - en(S["tga"], f)) / 1e6 - en(S["rrp"], f) / 1e3
    return fed, en(S["bce"], f) * en(S["eurusd"], f) / 1e6
f1, b1 = total(hoy); f0, b0 = total(antes); ch = ((f1 + b1) / (f0 + b0) - 1) * 100
pon("liquidez", color(ch, 1), f"{num(f1 + b1, 2)} bill. $ · {num(ch, 1, True)} % en 4 semanas (Fed neta {num((f1 - f0) * 1000, 0, True)} · BCE {num((b1 - b0) * 1000, 0, True)} mil M$)", dia(hoy))
# 2. Fed: probabilidades de la próxima reunión (FedWatch)
sem = "rojo" if a.prob_subida > 50 else "verde" if a.prob_bajada > 50 else "ambar"
pon("fed", sem, f"Próxima reunión: subida {num(a.prob_subida, 0)} % · bajada {num(a.prob_bajada, 0)} %", dia(d["actualizado"][:10]))
# 3. Rendimiento real a 10 años: cambio en 20 sesiones, umbral 10 pb
x, y = ult20(S["real10"]); pb = round((x - y) * 100, 1)
pon("reales", color(-pb, 10), f"{num(x, 2)} % · {num(pb, 0, True)} pb en 20 sesiones", dia(S["real10"][-1][0]))
# 4. Dólar (índice amplio): cambio en 20 sesiones, umbral 1 %
x, y = ult20(S["usd"]); c = (x / y - 1) * 100
pon("dolar", color(-c, 1), f"{num(x, 1)} · {num(c, 1, True)} % en 20 sesiones", dia(S["usd"][-1][0]))
# 5. Apetito por el riesgo: cuatro señales de −1 a +1; verde si suman ≥ 2, rojo si ≤ −2
vix = S["vix"][-1][1]; x, y = ult20(S["hy"]); hy = round((x - y) * 100, 1); x, y = ult20(S["sp500"]); sp = (x / y - 1) * 100
t = (vix < 18) - (vix > 25) + (hy <= -15) - (hy >= 15) + (sp >= 2) - (sp <= -2) + (a.fng >= 50) - (a.fng <= 25)
pon("riesgo", "verde" if t >= 2 else "rojo" if t <= -2 else "ambar",
    f"VIX {num(vix, 1)} · S&P {num(sp, 1, True)} % · crédito {num(hy, 0, True)} pb · miedo y codicia {a.fng}", dia(S["sp500"][-1][0]))

json.dump(d, open(a.archivo, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in P.items():
    print(f"{k:9}{v['semaforo']:6} {v['valor']} [{v['fecha']}]")
