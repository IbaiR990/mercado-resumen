# Cómo se actualiza `resumen.json`

Este repositorio solo guarda `resumen.json`, que lee el panel «Situación de mercado» de la interfaz Crypto Grid (abierta en local en el ordenador de Ibai). La página lo descarga de
`https://raw.githubusercontent.com/IbaiR990/mercado-resumen/main/resumen.json`.

El resumen se publica **lunes, miércoles y viernes**. Cada uno cubre lo ocurrido desde el anterior y mira hasta el siguiente.

Todo el texto va en **español de España**, claro y directo, sin jerga innecesaria. Es orientativo, nunca un consejo de inversión.

## Reglas
- Usa solo datos actuales y verificables. Nunca inventes precios, flujos, funding, cifras ni noticias.
- Si un dato no está disponible, déjalo fuera o escribe «desconocido». No adivines.
- Separa hechos de interpretación. No des las liquidaciones o niveles como objetivos garantizados.
- Plantea siempre un escenario alcista y uno bajista, con confirmación e invalidación.
- El abogado del diablo da el mejor argumento contra el sesgo principal.
- Máximo una frase citada literal por fuente; parafrasea el resto.
- Idea de fondo de Ibai: las noticias claramente bajistas abundan cerca de los mínimos y las alcistas cerca de los máximos; el mercado lo mueven sobre todo la liquidez y el crédito, y el IPC y la FOMC generan la volatilidad que él opera. Refléjalo en `sentimiento.lectura_contraria`, como aviso, no como señal.

## Pasos
1. Lee el `resumen.json` actual: conserva los `eventos` (calendario y resultados pasados).
2. Investiga con búsquedas web (Reuters, Bloomberg, CNBC, FT, WSJ, CoinDesk, The Block, Fed, BLS, BCE…): precio y tendencia de BTC/ETH y bolsas, flujos de ETF, índice de miedo y codicia, expectativas de la Fed (FedWatch), noticias clave desde el resumen anterior (48–72 h).
3. Si desde el resumen anterior hubo IPC, empleo (NFP), FOMC o BCE: rellena en ese evento `real`, `esperado`, `anterior`, `efecto` (`hawkish` | `dovish` | `neutral`) y `resumen` (una o dos frases, incluida la reacción del mercado). Rellena también `esperado`/`anterior` de los próximos eventos cuando haya consenso publicado.
4. Datos FRED, con WebFetch y las direcciones completas que vienen en las instrucciones de la tarea (la clave no va en este repositorio). El lector web tiene un cupo compartido y a menudo responde `RATE_LIMIT_EXCEEDED`: **no significa que la API esté caída**. Por eso:
   - Pide **una serie por paso, nunca varias a la vez**, y alterna con las búsquedas de noticias o con una espera de 15–20 s.
   - Si una falla, sigue con otra cosa y repítela una vez más tarde. Si vuelve a fallar, usa `https://fred.stlouisfed.org/series/CODIGO` para el último dato.
   - Si tampoco, conserva la serie anterior y escribe en `liquidez.texto` solo «Sin actualizar: X (dato del D)». No des explicaciones técnicas en el resumen.
   - Series (clave en `liquidez.series`): `WALCL` walcl, `WTREGEN` tga, `RRPONTSYD` rrp, `DGS10` dgs10, `DTWEXBGS` usd, `M2SL` m2, `DFII10` real10, `ECBASSETSW` bce, `DEXUSEU` eurusd, `VIXCLS` vix, `BAMLH0A0HYM2` hy, `SP500` sp500. Añade las fechas nuevas a las guardadas, omite los «.» y deja al menos 26 observaciones (14 en m2).
5. **Condiciones para BTC** (`condiciones`, obligatorio en cada publicación): con las series ya guardadas y `actualizado` al día, ejecuta `python3 scripts/semaforo.py resumen.json --fng N --prob-subida X --prob-bajada Y` (miedo y codicia, y probabilidades de FedWatch para la próxima reunión). El script pone color, valor y fecha; **no cambies los colores a mano**. Después redacta en cada punto `situacion` (una o dos frases con la situación actual) y `cambia` (qué lo pondría en verde), y `lectura`: cuántas se alinean y si hay además inversión técnica y cortos muy cargados (funding negativo con interés abierto alto), que es la combinación que podría dar un movimiento muy agresivo. Di también si no se da.

   | Punto | Verde (favorece a BTC) | Rojo |
   |---|---|---|
   | `liquidez`: Fed neta + BCE en $ | +1 % o más en 4 semanas | −1 % o menos |
   | `fed`: próxima reunión | bajada > 50 % | subida > 50 % |
   | `reales`: 10 años real | −10 pb o más en 20 sesiones | +10 pb o más |
   | `dolar`: índice amplio | −1 % o más en 20 sesiones | +1 % o más |
   | `riesgo`: VIX, crédito, S&P 500, miedo y codicia | suman ≥ 2 | suman ≤ −2 |

   Entre medias, ámbar.
6. Escribe el JSON nuevo (mismo esquema), valida que es JSON correcto, haz commit y push a `main`.

## Esquema
```json
{
  "version": 1,
  "actualizado": "2026-11-27T07:30:00+01:00",
  "sesgo": {"direccion": "alcista|bajista|neutral", "confianza": "baja|media|alta", "texto": "2-3 frases"},
  "lo_unico": "Lo único que hay que saber antes de operar hoy",
  "condiciones": {"puntos": {"liquidez": {"semaforo": "verde|ambar|rojo", "valor": "", "fecha": "", "situacion": "", "cambia": ""}, "fed": {}, "reales": {}, "dolar": {}, "riesgo": {}}, "lectura": ""},
  "macro": {"texto": "párrafo", "fed": {"tipo": "", "ultimo": "", "proximo": ""}, "bce": {"tipo": "", "ultimo": "", "proximo": ""}},
  "sentimiento": {"tono": -1.0, "etiqueta": "Muy negativo", "texto": "", "lectura_contraria": ""},
  "escenarios": {
    "alcista": {"texto": "", "confirmacion": "", "invalidacion": ""},
    "bajista": {"texto": "", "confirmacion": "", "invalidacion": ""}
  },
  "abogado_diablo": "",
  "proximas_24h": ["qué vigilar", "qué cambiaría el sesgo"],
  "titulares": [{"t": "titular en español", "fuente": "", "tono": -1, "url": "", "fecha": "AAAA-MM-DD"}],
  "eventos": [{"id": "CPI-2026-12-10", "tipo": "CPI|NFP|FOMC|BCE", "nombre": "", "t": "2026-12-10T13:30:00Z",
               "real": "", "esperado": "", "anterior": "", "efecto": "hawkish|dovish|neutral", "resumen": ""}],
  "liquidez": {"fuente": "FRED", "series": {"walcl": [["AAAA-MM-DD", 0]], "tga": [], "rrp": [], "dgs10": [], "usd": [], "m2": [], "real10": [], "bce": [], "eurusd": [], "vix": [], "hy": [], "sp500": []}, "texto": ""},
  "fuentes": [{"t": "", "url": ""}]
}
```
- `proximas_24h` se muestra como «Hasta el próximo resumen»: cubre los días hasta la siguiente publicación.
- `tono`: de -1 (muy negativo) a 1 (muy positivo). `titulares`: 5–8, `tono` -1, 0 o 1.
- Series en orden de fecha ascendente. Unidades FRED: WALCL y WTREGEN en millones de $, RRPONTSYD en miles de millones.
- Horas de `eventos` en UTC: IPC y NFP 08:30 Nueva York; FOMC 14:00 Nueva York; BCE 14:15 Fráncfort.
