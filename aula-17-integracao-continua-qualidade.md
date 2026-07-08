# Aula 17 — Integração Contínua, Qualidade Automatizada, Métricas e Gestão de Defeitos — LocalEats

**Disciplina:** Qualidade de Software — Centro Universitário Senac-RS
**Prof.:** Luciano Zanuz
**Sistema em análise:** [LocalEats](https://local-eats-unisenac.vercel.app/)

## 1. Repositório da Atividade

| Item | Descrição |
|---|---|
| Nome do repositório | `Qualidade-de-Software-Aula-17` |
| Link do repositório | `https://github.com/juanJNR/Qualidade-de-Software-Aula-17.` |

Estrutura de diretórios utilizada:

```
localeats-ci-laboratorio/
├── tests/
│   └── test_taxa_entrega.py
├── .github/
│   └── workflows/
│       └── quality.yml
├── taxa_entrega.py
└── requirements.txt
```

---

## 2. Planejamento da Funcionalidade

| Item | Descrição |
|---|---|
| Título da Issue | `Implementar cálculo de taxa de entrega por distância` |
| Objetivo da funcionalidade | Calcular automaticamente o valor da taxa de entrega do pedido com base na distância informada, aplicando taxa fixa até 3 km e taxa proporcional acima disso |
| Link da Issue | `https://github.com/juanJNR/Qualidade-de-Software-Aula-17/issues/1` |

---

## 3. Teste Automatizado

| Item | Descrição |
|---|---|
| Tipo de teste | Unitário |
| Objetivo do teste | Garantir que a taxa de entrega é calculada corretamente para distâncias dentro e fora do limite de 3 km, e que distâncias inválidas geram erro |
| Link para o arquivo do teste | `tests/test_taxa_entrega.py` |

Código do teste criado:

```python
import pytest
from taxa_entrega import calcular_taxa_entrega


def test_taxa_fixa_ate_3km():
    assert calcular_taxa_entrega(2) == 5.0


def test_taxa_fixa_no_limite_de_3km():
    assert calcular_taxa_entrega(3) == 5.0


def test_taxa_proporcional_acima_de_3km():
    assert calcular_taxa_entrega(5) == 8.0


def test_distancia_negativa_gera_erro():
    with pytest.raises(ValueError):
        calcular_taxa_entrega(-1)
```

---

## 4. Pipeline de Integração Contínua

| Item | Descrição |
|---|---|
| Nome do workflow | `Quality Check` |
| Evento que dispara a execução | `push` e `pull_request` na branch `main` |
| Link para o arquivo do workflow | `.github/workflows/quality.yml` |
| Link de uma execução do workflow | `https://github.com/juanJNR/Qualidade-de-Software-Aula-17/actions/runs/28914673636/job/85779060430` |

Código do workflow:

```yaml
name: Quality Check

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout do código
        uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Instalar dependências
        run: pip install -r requirements.txt

      - name: Executar testes automatizados
        run: pytest -v --junitxml=resultados.xml

      - name: Publicar resultados dos testes
        if: always()
        uses: actions/upload-artifact@v4
        with:
          name: resultados-testes
          path: resultados.xml
```

---

## 5. Indicadores de Qualidade

| Indicador | Valor |
|---|---|
| Quantidade de testes executados | 4 |
| Quantidade de testes aprovados | 4 |
| Quantidade de testes com falha | 0 |
| Status final do pipeline | ✅ Sucesso |

---

## 6. Registro de Defeito

| Item | Descrição |
|---|---|
| Título do defeito | `Taxa de entrega calculada incorretamente para distância exatamente igual a 3km` |
| Severidade | Média |
| Link da Issue | `https://github.com/juanJNR/Qualidade-de-Software-Aula-17/issues/2` |

**Qual foi o defeito?**
A implementação inicial usava `distancia_km < 3` em vez de `<= 3`, fazendo
com que uma entrega de exatamente 3 km fosse cobrada com taxa proporcional
em vez da taxa fixa esperada pela regra de negócio.

**Como ele foi identificado?**
Ao adicionar um novo teste unitário cobrindo o valor limite (`distancia_km = 3`)
durante a revisão de código, o teste falhou e evidenciou a inconsistência.

**Como foi corrigido?**
A condição foi ajustada de `<` para `<=` na função `calcular_taxa_entrega`, e
o novo teste do valor limite foi incorporado à suíte, passando a rodar
automaticamente no pipeline de CI a cada push.
