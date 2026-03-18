# Dashboard Financeiro para PMEs

Dashboard de controladoria gerado como arquivo HTML estático via Python + Plotly. Sem servidor, sem framework — abre direto no navegador.

![Preview do painel](images/painel.png)

---

## O que tem no painel

**Visão Geral**
- KPIs de receita, EBITDA, margem e inadimplência com sparklines e variação mensal
- Cascata DRE (Waterfall) de Receita Bruta até EBITDA
- Evolução temporal de Receita, Custo e EBITDA

**Análise de Receita**
- Scatter de risco de clientes: PMR × inadimplência, tamanho do bubble proporcional à receita
- Margem por produto (barras horizontais)
- Receita por segmento de mercado

**Ciclo Financeiro**
- Evolução de PMR, PME e PMP ao longo do tempo

**Alertas**
- Painel de alertas operacionais e financeiros com nível de severidade

Todos os gráficos têm filtro por período: **Mês / Trimestre / Ano**. Os dados das três visões são pré-renderizados em Python — o JavaScript só alterna visibilidade, sem recalcular nada.

---

## Tecnologias

- Python 3.12 + [Plotly](https://plotly.com/python/) para geração dos gráficos
- HTML/CSS/JS vanilla para o shell do painel
- IBM Plex Sans + IBM Plex Mono via Google Fonts
- Plotly via CDN (`plotly-2.32.0.min.js`) — sem dependências extras no browser

---

## Como usar

**1. Clone o repositório**

```bash
git clone <url-do-repo>
cd controladoria_de_PMEs
```

**2. Crie o ambiente virtual e instale as dependências**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**3. Gere o dashboard**

```bash
python gerar_dashboard.py
```

Isso cria (ou sobrescreve) o arquivo `dashboard.html` na raiz do projeto.

**4. Abra no navegador**

```bash
xdg-open dashboard.html   # Linux
open dashboard.html        # macOS
start dashboard.html       # Windows
```

---

## Estrutura do projeto

```
.
├── gerar_dashboard.py   # script principal — gera o dashboard.html
├── dashboard.html       # arquivo gerado (não editar manualmente)
├── requirements.txt
├── images/
│   └── painel.png       # screenshot para o README
└── .gitignore
```

---

## Customização

Todos os dados, cores e textos ficam em `gerar_dashboard.py`. Para adaptar ao seu cliente:

- **Dados:** edite os dicts dentro de cada função `build_*`
- **Cores:** altere as constantes no topo do arquivo (`ACCENT`, `AMBER`, `PURPLE`, etc.)
- **Nome/empresa:** busque por `"Hervller Analytics"` no template HTML dentro do script

Após qualquer alteração, rode `python gerar_dashboard.py` para regenerar o HTML.

---

## Licença

MIT
