# Atividade de QA com APIs — SWAPI

Atividade prática de QA explorando a [SWAPI (Star Wars API)](https://swapi.dev), com análise de respostas JSON e testes automatizados em Python.

## Conteúdo

| Arquivo | Descrição |
|---|---|
| `swapi_qa_atividade.ipynb` | Notebook completo para Google Colab |
| `run_swapi.py` | Script Python para rodar localmente |

## O que foi feito

- Consulta a 4 endpoints da SWAPI (personagens, planeta e nave)
- Análise QA das respostas: status code, campos presentes, integridade do JSON
- 5 validações propostas para o endpoint da Millennium Falcon
- 15 testes automatizados com `assert` cobrindo os 3 endpoints
- Teste negativo validando retorno 404 para ID inexistente

## Endpoints testados

| Endpoint | Recurso |
|---|---|
| `/api/people/10/` | Obi-Wan Kenobi |
| `/api/people/13/` | Chewbacca |
| `/api/planets/2/` | Alderaan |
| `/api/starships/10/` | Millennium Falcon |
| `/api/people/9999/` | ID inválido (teste negativo) |

## Como rodar localmente

```bash
pip install requests
python run_swapi.py
```

> O notebook também funciona offline via fallback local caso a internet esteja indisponível.

## Tecnologias

- Python 3.11
- `requests`
- Google Colab / Jupyter Notebook
