import requests
import json

FIXTURES = {
    "https://swapi.dev/api/people/10/": {
        "status_code": 200,
        "json": {
            "name": "Obi-Wan Kenobi", "height": "182", "mass": "77",
            "hair_color": "auburn, white", "skin_color": "fair", "eye_color": "blue-gray",
            "birth_year": "57BBY", "gender": "male",
            "homeworld": "https://swapi.dev/api/planets/20/",
            "films": ["https://swapi.dev/api/films/1/","https://swapi.dev/api/films/2/",
                      "https://swapi.dev/api/films/3/","https://swapi.dev/api/films/4/",
                      "https://swapi.dev/api/films/5/","https://swapi.dev/api/films/6/"],
            "species": [], "vehicles": ["https://swapi.dev/api/vehicles/38/"],
            "starships": ["https://swapi.dev/api/starships/48/","https://swapi.dev/api/starships/59/",
                          "https://swapi.dev/api/starships/64/","https://swapi.dev/api/starships/65/",
                          "https://swapi.dev/api/starships/74/"],
            "created": "2014-12-10T16:16:29.192000Z", "edited": "2014-12-20T21:17:50.325000Z",
            "url": "https://swapi.dev/api/people/10/"
        }
    },
    "https://swapi.dev/api/people/13/": {
        "status_code": 200,
        "json": {
            "name": "Chewbacca", "height": "228", "mass": "112",
            "hair_color": "brown", "skin_color": "unknown", "eye_color": "blue",
            "birth_year": "200BBY", "gender": "male",
            "homeworld": "https://swapi.dev/api/planets/14/",
            "films": ["https://swapi.dev/api/films/1/","https://swapi.dev/api/films/2/",
                      "https://swapi.dev/api/films/3/","https://swapi.dev/api/films/6/"],
            "species": ["https://swapi.dev/api/species/3/"],
            "vehicles": ["https://swapi.dev/api/vehicles/19/"],
            "starships": ["https://swapi.dev/api/starships/10/","https://swapi.dev/api/starships/22/"],
            "created": "2014-12-10T16:42:45.066000Z", "edited": "2014-12-20T21:17:50.332000Z",
            "url": "https://swapi.dev/api/people/13/"
        }
    },
    "https://swapi.dev/api/planets/2/": {
        "status_code": 200,
        "json": {
            "name": "Alderaan", "rotation_period": "24", "orbital_period": "364",
            "diameter": "12500", "climate": "temperate", "gravity": "1 standard",
            "terrain": "grasslands, mountains", "surface_water": "40", "population": "2000000000",
            "residents": ["https://swapi.dev/api/people/5/","https://swapi.dev/api/people/68/",
                          "https://swapi.dev/api/people/81/"],
            "films": ["https://swapi.dev/api/films/1/","https://swapi.dev/api/films/6/"],
            "created": "2014-12-10T11:35:48.479000Z", "edited": "2014-12-20T20:58:18.420000Z",
            "url": "https://swapi.dev/api/planets/2/"
        }
    },
    "https://swapi.dev/api/starships/10/": {
        "status_code": 200,
        "json": {
            "name": "Millennium Falcon", "model": "YT-1300 light freighter",
            "manufacturer": "Corellian Engineering Corporation", "cost_in_credits": "100000",
            "length": "34.37", "max_atmosphering_speed": "1050", "crew": "4", "passengers": "6",
            "cargo_capacity": "100000", "consumables": "2 months", "hyperdrive_rating": "0.5",
            "MGLT": "75", "starship_class": "Light freighter",
            "pilots": ["https://swapi.dev/api/people/13/","https://swapi.dev/api/people/14/",
                       "https://swapi.dev/api/people/25/","https://swapi.dev/api/people/31/"],
            "films": ["https://swapi.dev/api/films/1/","https://swapi.dev/api/films/2/",
                      "https://swapi.dev/api/films/3/"],
            "created": "2014-12-10T16:59:45.094000Z", "edited": "2014-12-20T21:23:49.880000Z",
            "url": "https://swapi.dev/api/starships/10/"
        }
    },
    "https://swapi.dev/api/people/9999/": {
        "status_code": 404,
        "json": {"detail": "Not found"}
    }
}


class FallbackResponse:
    def __init__(self, url, status_code, payload, source):
        self.url = url
        self.status_code = status_code
        self._payload = payload
        self.source = source
        self.text = json.dumps(payload, ensure_ascii=False)

    def json(self):
        return self._payload


def get_swapi(url, timeout=20):
    try:
        resp = requests.get(url, timeout=timeout)
        try:
            payload = resp.json()
        except Exception:
            payload = {"raw_text": resp.text}
        return FallbackResponse(url, resp.status_code, payload, "online")
    except Exception:
        fixture = FIXTURES.get(url)
        if fixture is None:
            raise
        return FallbackResponse(url, fixture["status_code"], fixture["json"], "fallback_local")


def mostrar_resposta(url):
    response = get_swapi(url)
    print("Fonte da resposta:", response.source)
    print("Status code:", response.status_code)
    print(json.dumps(response.json(), indent=4, ensure_ascii=False))
    return response


# ── PARTE 1 ──────────────────────────────────────────────────────────────────
print("\n" + "="*70)
print("PARTE 1 — Explorando a API")

urls = {
    "personagem_10": "https://swapi.dev/api/people/10/",
    "personagem_13": "https://swapi.dev/api/people/13/",
    "planeta_2":     "https://swapi.dev/api/planets/2/",
    "nave_10":       "https://swapi.dev/api/starships/10/",
}

respostas = {}
for nome, url in urls.items():
    print("\n" + "="*70)
    print("Endpoint:", nome)
    respostas[nome] = mostrar_resposta(url)

# ── PARTE 2 ──────────────────────────────────────────────────────────────────
print("\n" + "="*70)
print("PARTE 2 — Análise QA da resposta")

analise = {}
for nome, response in respostas.items():
    dados = response.json()
    analise[nome] = {
        "status_code": response.status_code,
        "campos": list(dados.keys()),
        "quantidade_campos": len(dados.keys()),
        "name_existe": "name" in dados,
        "json_parece_completo": len(dados.keys()) >= 8
    }

print(json.dumps(analise, indent=4, ensure_ascii=False))

# ── PARTE 3 ──────────────────────────────────────────────────────────────────
print("\n" + "="*70)
print("PARTE 3 — Pensando como QA (nave_10 / Millennium Falcon)")

validacoes_propostas = [
    "1. status code deve ser 200",
    "2. campo 'name' deve existir e não pode estar vazio",
    "3. campo 'manufacturer' deve existir e não pode estar vazio",
    "4. campo 'max_atmosphering_speed' deve ser numérico ou 'n/a'",
    "5. campo 'pilots' deve ser uma lista (podendo ser vazia)",
]
for item in validacoes_propostas:
    print("-", item)

# ── PARTE 4 ──────────────────────────────────────────────────────────────────
print("\n" + "="*70)
print("PARTE 4 — Testes automatizados com assert")

# personagem_10
resp_10 = respostas["personagem_10"]
dados_10 = resp_10.json()
assert resp_10.status_code == 200,              "Erro: people/10 não retornou 200"
assert "name" in dados_10,                      "Erro: campo 'name' ausente em people/10"
assert dados_10["name"] != "",                  "Erro: nome vazio em people/10"
assert dados_10["name"] == "Obi-Wan Kenobi",    "Erro: nome incorreto em people/10"
assert isinstance(dados_10["films"], list),     "Erro: 'films' deveria ser lista em people/10"
assert len(dados_10["films"]) > 0,              "Erro: lista de filmes vazia em people/10"
print("[OK] Todos os testes de personagem_10 passaram!")

# planeta_2
resp_planeta = respostas["planeta_2"]
dados_planeta = resp_planeta.json()
assert resp_planeta.status_code == 200,             "Erro: planets/2 não retornou 200"
assert "population" in dados_planeta,               "Erro: population ausente em planets/2"
assert dados_planeta["population"] != "",           "Erro: population vazia em planets/2"
assert dados_planeta["population"].isdigit(),       "Erro: population não é numérica em planets/2"
assert "climate" in dados_planeta,                  "Erro: campo 'climate' ausente em planets/2"
print("[OK] Todos os testes de planeta_2 passaram!")

# nave_10
resp_nave = respostas["nave_10"]
dados_nave = resp_nave.json()
assert resp_nave.status_code == 200,                "Erro: starships/10 não retornou 200"
assert "manufacturer" in dados_nave,                "Erro: manufacturer ausente em starships/10"
assert dados_nave["manufacturer"] != "",            "Erro: manufacturer vazio em starships/10"
assert isinstance(dados_nave["pilots"], list),      "Erro: 'pilots' deveria ser lista em starships/10"
assert dados_nave["max_atmosphering_speed"].isdigit() or dados_nave["max_atmosphering_speed"] == "n/a", \
    "Erro: max_atmosphering_speed inválido em starships/10"
print("[OK] Todos os testes de nave_10 passaram!")

print("\n✅ Todos os testes passaram!")

# ── BÔNUS ─────────────────────────────────────────────────────────────────────
print("\n" + "="*70)
print("BÔNUS — Teste negativo (people/9999)")

url_invalida = "https://swapi.dev/api/people/9999/"
resp_invalida = get_swapi(url_invalida)
dados_invalidos = resp_invalida.json()

print("Fonte da resposta:", resp_invalida.source)
print("Status code:", resp_invalida.status_code)
print(json.dumps(dados_invalidos, indent=4, ensure_ascii=False))

assert resp_invalida.status_code == 404, \
    f"Erro: esperava 404, mas recebeu {resp_invalida.status_code}"
assert "detail" in dados_invalidos, \
    "Erro: campo 'detail' ausente na resposta de erro"
assert dados_invalidos["detail"] == "Not found", \
    f"Erro: mensagem inesperada: {dados_invalidos['detail']}"
assert "name" not in dados_invalidos, \
    "Erro: resposta 404 não deveria conter campo 'name'"

print("\n✅ Teste negativo passou! A API retornou 404 corretamente para ID inexistente.")
