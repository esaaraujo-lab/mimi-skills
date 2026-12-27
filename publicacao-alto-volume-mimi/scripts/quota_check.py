#!/usr/bin/env python3
"""Diagnóstico de cota de publicação (somente leitura).

Equivalente seguro do curl: token vem do ambiente/cofre, nunca do chat/argumento.
  IG_USER_ID=... IG_ACCESS_TOKEN=... python3 quota_check.py
Sem as variáveis: imprime o comando-modelo com placeholders e sai sem rede.
"""
import json, os, sys, urllib.parse, urllib.request, urllib.error

def main() -> int:
    uid, token = os.environ.get("IG_USER_ID", ""), os.environ.get("IG_ACCESS_TOKEN", "")
    if not uid or not token:
        print("Placeholders — preencha pelo cofre/ambiente, nunca pelo chat:")
        print('  curl -s "https://graph.facebook.com/v21.0/{IG_USER_ID}/content_publishing_limit'
              '?fields=config,quota_usage&access_token={IG_ACCESS_TOKEN}"')
        print("Sem IG_USER_ID/IG_ACCESS_TOKEN no ambiente: nenhuma chamada feita.")
        return 0
    q = urllib.parse.urlencode({"fields": "config,quota_usage", "access_token": token})
    url = f"https://graph.facebook.com/v21.0/{uid}/content_publishing_limit?{q}"
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            payload = json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        payload = json.loads(e.read().decode() or "{}")
        err = payload.get("error", {})
        print(json.dumps({"http": e.code, "code": err.get("code"),
                          "error_subcode": err.get("error_subcode"),
                          "fbtrace_id": err.get("fbtrace_id"),
                          "message": err.get("message")}, ensure_ascii=False))
        return 1
    data = (payload.get("data") or [{}])[0]
    usage, total = data.get("quota_usage"), (data.get("config") or {}).get("quota_total")
    print(json.dumps({"quota_usage": usage, "quota_total": total,
                      "restante": (total - usage) if isinstance(total, int) and isinstance(usage, int) else None,
                      "leitura": "janela móvel 24h; comparar com orçamento da casa (12 rota atual)"},
                     ensure_ascii=False))
    return 0

if __name__ == "__main__":
    sys.exit(main())
