## 👥 Integrantes
- Juan — 071920005

# localeats-ci-laboratorio

Repositório específico para a atividade da **Aula 17 — Integração Contínua,
Qualidade Automatizada, Métricas e Gestão de Defeitos**, da disciplina
Qualidade de Software (Centro Universitário Senac-RS, Prof. Luciano Zanuz).

Sistema de referência: [LocalEats](https://local-eats-unisenac.vercel.app/)

## Estrutura

```
localeats-ci-laboratorio/
├── .github/
│   └── workflows/
│       └── quality.yml       # Pipeline de CI (GitHub Actions)
├── tests/
│   └── test_taxa_entrega.py  # Testes automatizados
├── taxa_entrega.py           # Funcionalidade implementada
├── requirements.txt
└── README.md
```

## Funcionalidade

Cálculo da taxa de entrega com base na distância:
- até 3 km (inclusive): taxa fixa de R$ 5,00
- acima de 3 km: R$ 5,00 + R$ 1,50 por km excedente
- distância negativa: gera erro

## Como rodar localmente

```bash
pip install -r requirements.txt
pytest -v
```

## Pipeline de CI

O workflow `.github/workflows/quality.yml` executa automaticamente os testes
a cada `push` ou `pull_request` na branch `main`.

## Relatório completo da atividade

O documento com todas as evidências (Issues, execuções do Actions, registro
de defeito etc.) está no repositório principal do grupo, em:
`docs/aula-17-integracao-continua-qualidade/aula-17-integracao-continua-qualidade.md`
