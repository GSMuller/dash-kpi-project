import plotly.graph_objects as go
import plotly.io as pio
import json

BG = "#0B1120"
CARD = "#111827"
SURFACE = "#1E2D45"
ACCENT = "#00C9A7"
AMBER = "#F59E0B"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
PURPLE = "#7C3AED"
RED = "#EF4444"
GRID = "rgba(255,255,255,0.05)"
FONT_MONO = "IBM Plex Mono"
FONT_SANS = "IBM Plex Sans"

BASE_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family=FONT_SANS, color=MUTED, size=11),
    margin=dict(l=8, r=8, t=8, b=8),
    legend=dict(
        bgcolor="rgba(0,0,0,0)",
        font=dict(family=FONT_SANS, color=MUTED, size=11),
        orientation="h",
        yanchor="bottom", y=1.02, xanchor="left", x=0,
    ),
    hoverlabel=dict(
        bgcolor=SURFACE,
        bordercolor="rgba(255,255,255,0.08)",
        font=dict(family=FONT_SANS, color=TEXT, size=12),
    ),
)

XAXIS_BASE = dict(
    gridcolor=GRID,
    gridwidth=0.5,
    linecolor=GRID,
    tickfont=dict(family=FONT_MONO, color=MUTED, size=10),
    showgrid=True,
    zeroline=False,
)

YAXIS_BASE = dict(
    gridcolor=GRID,
    gridwidth=0.5,
    linecolor=GRID,
    tickfont=dict(family=FONT_MONO, color=MUTED, size=10),
    showgrid=True,
    zeroline=False,
)


def fig_to_div(fig, div_id, height="100%"):
    config = dict(
        displayModeBar=False,
        responsive=True,
        staticPlot=False,
    )
    html = pio.to_html(
        fig,
        include_plotlyjs=False,
        full_html=False,
        div_id=div_id,
        config=config,
        default_width="100%",
        default_height=height,
    )
    return html


def build_waterfall():
    labels = ["Receita Bruta", "Deduções", "Margem Bruta", "Desp. Operac.", "EBITDA"]
    values = [4200, -600, -600, -700, 500]
    measures = ["absolute", "relative", "relative", "relative", "total"]
    colors = {
        "increasing": {"marker": {"color": ACCENT}},
        "decreasing": {"marker": {"color": AMBER}},
        "total": {"marker": {"color": "#334155"}},
    }
    fig = go.Figure(go.Waterfall(
        orientation="v",
        measure=measures,
        x=labels,
        y=values,
        connector={"line": {"color": "rgba(255,255,255,0.1)", "width": 1, "dash": "dot"}},
        increasing={"marker": {"color": ACCENT, "line": {"color": "rgba(0,201,167,0.3)", "width": 1}}},
        decreasing={"marker": {"color": AMBER, "line": {"color": "rgba(245,158,11,0.3)", "width": 1}}},
        totals={"marker": {"color": "#334155", "line": {"color": "rgba(51,65,85,0.5)", "width": 1}}},
        textposition="outside",
        textfont=dict(family=FONT_MONO, color=MUTED, size=10),
        text=["R$ 4,2M", "-R$ 600k", "-R$ 600k", "-R$ 700k", "R$ 940k"],
        hovertemplate="<b>%{x}</b><br>R$ %{y:,.0f}k<extra></extra>",
    ))
    layout = dict(**BASE_LAYOUT)
    layout["xaxis"] = dict(**XAXIS_BASE)
    layout["yaxis"] = dict(**YAXIS_BASE, tickprefix="R$ ", ticksuffix="k")
    layout["showlegend"] = False
    fig.update_layout(**layout)
    return fig


def build_timeseries(key="mes"):
    data = {
        "mes": {
            "labels": ["abr/25","mai/25","jun/25","jul/25","ago/25","set/25","out/25","nov/25","dez/25","jan/26","fev/26","mar/26"],
            "rec":   [3400,3520,3600,3750,3820,3900,3980,4050,4100,4050,4100,4200],
            "cus":   [2200,2280,2320,2400,2440,2480,2530,2570,2600,2550,2580,2640],
            "ebt":   [700,750,780,820,840,860,890,910,930,900,910,940],
        },
        "trimestre": {
            "labels": ["2T25","3T25","4T25","1T26"],
            "rec":   [10520,11470,12150,12350],
            "cus":   [6800,7340,7700,7770],
            "ebt":   [2230,2460,2640,2650],
        },
        "ano": {
            "labels": ["mar/25","jun/25","set/25","dez/25","mar/26"],
            "rec":   [3400,3750,3900,4100,4200],
            "cus":   [2200,2400,2480,2600,2640],
            "ebt":   [700,820,860,930,940],
        },
    }
    d = data[key]
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=d["labels"], y=d["rec"], name="Receita",
        line=dict(color=ACCENT, width=2, shape="spline", smoothing=0.8),
        fill="tozeroy", fillcolor="rgba(0,201,167,0.08)",
        mode="lines",
        hovertemplate="<b>Receita</b><br>R$ %{y:.0f}k<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=d["labels"], y=d["cus"], name="Custo",
        line=dict(color=AMBER, width=2, shape="spline", smoothing=0.8),
        mode="lines",
        hovertemplate="<b>Custo</b><br>R$ %{y:.0f}k<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=d["labels"], y=d["ebt"], name="EBITDA",
        line=dict(color=PURPLE, width=2, shape="spline", smoothing=0.8),
        mode="lines",
        hovertemplate="<b>EBITDA</b><br>R$ %{y:.0f}k<extra></extra>",
    ))
    layout = dict(**BASE_LAYOUT)
    layout["xaxis"] = dict(**XAXIS_BASE)
    layout["yaxis"] = dict(**YAXIS_BASE, tickprefix="R$ ", ticksuffix="k")
    layout["hovermode"] = "x unified"
    layout["hoverlabel"] = dict(bgcolor=SURFACE, bordercolor="rgba(255,255,255,0.08)", font=dict(family=FONT_SANS, color=TEXT, size=12))
    fig.update_layout(**layout)
    return fig


def build_scatter():
    clients = [
        ("Metalúrgica Forjatel", 12, 1.1, 720),
        ("Distribuidora Carvex", 17, 1.6, 480),
        ("Atacado Nordex", 21, 2.0, 560),
        ("Logística RealMove", 25, 1.8, 400),
        ("Grupo Mercantel", 28, 2.4, 780),
        ("Construtora Palmax", 32, 2.9, 490),
        ("Servcorp Brasil", 35, 3.4, 820),
        ("Rede Suprivel", 38, 3.1, 390),
        ("Tecverde Ind.", 42, 3.8, 640),
        ("Comércio Estação", 44, 4.2, 530),
        ("Grupo Alvorada", 48, 4.5, 920),
        ("Frigorífico Campal", 51, 3.9, 470),
        ("Transporte Velox", 55, 5.1, 740),
        ("Pharma Distribuidora", 58, 5.6, 560),
        ("Importadora Tradex", 62, 5.2, 620),
        ("Software Solutech", 18, 0.8, 350),
        ("Construtora Nexar", 14, 1.3, 440),
        ("Varejo Maxiponto", 60, 6.1, 1050),
        ("Alimentos Plenor", 45, 2.7, 540),
        ("Energia Sollis", 33, 4.8, 650),
    ]

    def color(pmr, inadimp):
        high_x = pmr > 30
        high_y = inadimp > 3
        if not high_x and not high_y:
            return ACCENT
        if high_x and not high_y:
            return AMBER
        if not high_x and high_y:
            return AMBER
        return RED

    def risk_label(pmr, inadimp):
        high_x = pmr > 30
        high_y = inadimp > 3
        if not high_x and not high_y:
            return "Q1 — Baixo Risco"
        if high_x and high_y:
            return "Q4 — Alto Risco"
        return "Q2/Q3 — Risco Moderado"

    names = [c[0] for c in clients]
    pmr = [c[1] for c in clients]
    inadimp = [c[2] for c in clients]
    rev = [c[3] for c in clients]
    colors_list = [color(c[1], c[2]) for c in clients]
    sizes = [max(10, r / 50) for r in rev]

    custom = [[n, p, i, r] for n, p, i, r in zip(names, pmr, inadimp, rev)]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=pmr, y=inadimp,
        mode="markers",
        marker=dict(
            color=colors_list,
            size=sizes,
            opacity=0.85,
            line=dict(color="rgba(255,255,255,0.15)", width=1),
        ),
        customdata=custom,
        hovertemplate=(
            "<b>%{customdata[0]}</b><br>"
            "PMR: %{customdata[1]}d<br>"
            "Inadipl.: %{customdata[2]:.1f}%<br>"
            "Receita: R$ %{customdata[3]}k"
            "<extra></extra>"
        ),
        showlegend=False,
    ))
    layout = dict(**BASE_LAYOUT)
    layout["xaxis"] = dict(**XAXIS_BASE, title=dict(text="PMR (dias)", font=dict(family=FONT_MONO, color=MUTED, size=10)), range=[0, 70])
    layout["yaxis"] = dict(**YAXIS_BASE, title=dict(text="Inadimplência (%)", font=dict(family=FONT_MONO, color=MUTED, size=10)), range=[0, 7])
    layout["showlegend"] = False
    layout["shapes"] = [
        dict(type="line", x0=30, x1=30, y0=0, y1=7, line=dict(color="rgba(255,255,255,0.15)", width=1, dash="dash")),
        dict(type="line", x0=0, x1=70, y0=3, y1=3, line=dict(color="rgba(255,255,255,0.15)", width=1, dash="dash")),
    ]
    fig.update_layout(**layout)
    return fig


def build_hbar(key="mes"):
    data = {
        "mes":       [48, 42, 39, 35, 31, 28],
        "trimestre": [49, 43, 40, 36, 32, 29],
        "ano":       [51, 45, 42, 37, 33, 30],
    }
    products = ["Consultoria Financ.", "Software ERP", "Serv. Contábeis", "Auditoria Interna", "Folha de Pagamento", "Gestão Tributária"]
    vals = data[key]
    alphas = [1.0, 0.88, 0.76, 0.64, 0.52, 0.40]
    bar_colors = [f"rgba(0,201,167,{a})" for a in alphas]

    fig = go.Figure(go.Bar(
        y=products,
        x=vals,
        orientation="h",
        marker=dict(color=bar_colors, line=dict(color="rgba(0,201,167,0.3)", width=1)),
        text=[f"{v}%" for v in vals],
        textposition="outside",
        textfont=dict(family=FONT_MONO, color=MUTED, size=10),
        hovertemplate="<b>%{y}</b><br>Margem: %{x}%<extra></extra>",
    ))
    layout = dict(**BASE_LAYOUT)
    yaxis_hbar = dict(**YAXIS_BASE)
    yaxis_hbar["showgrid"] = False
    layout["xaxis"] = dict(**XAXIS_BASE, range=[0, 65], ticksuffix="%")
    layout["yaxis"] = yaxis_hbar
    layout["showlegend"] = False
    layout["margin"] = dict(l=8, r=50, t=8, b=8)
    fig.update_layout(**layout)
    return fig


def build_receita_seg():
    segments = ["Indústria", "Varejo", "Serviços", "Agro", "Tech", "Saúde"]
    values = [1240, 980, 760, 520, 430, 270]
    fig = go.Figure(go.Bar(
        x=segments,
        y=values,
        marker=dict(color=ACCENT, opacity=0.7, line=dict(color="rgba(0,201,167,0.4)", width=1)),
        hovertemplate="<b>%{x}</b><br>R$ %{y}k<extra></extra>",
    ))
    layout = dict(**BASE_LAYOUT)
    layout["xaxis"] = dict(**XAXIS_BASE)
    layout["yaxis"] = dict(**YAXIS_BASE, tickprefix="R$ ", ticksuffix="k")
    layout["showlegend"] = False
    fig.update_layout(**layout)
    return fig


def build_ciclo(key="mes"):
    data = {
        "mes": {
            "labels": ["abr/25","mai/25","jun/25","jul/25","ago/25","set/25","out/25","nov/25","dez/25","jan/26","fev/26","mar/26"],
            "pmr": [34,33,32,32,31,31,30,31,32,31,31,31],
            "pme": [24,23,23,22,22,22,21,22,23,22,22,22],
            "pmp": [14,14,15,15,15,15,15,15,14,15,15,15],
        },
        "trimestre": {
            "labels": ["2T25","3T25","4T25","1T26"],
            "pmr": [33,31,32,31],
            "pme": [23,22,23,22],
            "pmp": [14,15,15,15],
        },
        "ano": {
            "labels": ["mar/25","jun/25","set/25","dez/25","mar/26"],
            "pmr": [34,32,31,32,31],
            "pme": [24,22,22,23,22],
            "pmp": [14,15,15,14,15],
        },
    }
    d = data[key]
    fig = go.Figure()
    for label, vals, color in [("PMR", d["pmr"], ACCENT), ("PME", d["pme"], AMBER), ("PMP", d["pmp"], PURPLE)]:
        fig.add_trace(go.Scatter(
            x=d["labels"], y=vals, name=label,
            line=dict(color=color, width=2, shape="spline", smoothing=0.8),
            mode="lines",
            hovertemplate=f"<b>{label}</b>: %{{y}}d<extra></extra>",
        ))
    layout = dict(**BASE_LAYOUT)
    layout["xaxis"] = dict(**XAXIS_BASE)
    layout["yaxis"] = dict(**YAXIS_BASE, ticksuffix="d")
    layout["hovermode"] = "x unified"
    fig.update_layout(**layout)
    return fig


def sparkline_svg(data, color, width=80, height=40):
    mn, mx = min(data), max(data)
    rng = mx - mn or 1
    pad = 2
    pts = []
    for i, v in enumerate(data):
        x = pad + i / (len(data) - 1) * (width - pad * 2)
        y = height - pad - (v - mn) / rng * (height - pad * 2)
        pts.append(f"{x:.1f},{y:.1f}")
    points = " ".join(pts)
    return f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}"><polyline points="{points}" fill="none" stroke="{color}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def get_plotly_cdn():
    return '<script src="https://cdn.plot.ly/plotly-2.32.0.min.js"></script>'


def build_all_chart_divs():
    charts = {}

    charts["waterfall"] = fig_to_div(build_waterfall(), "plot-waterfall", "260px")
    charts["timeseries_mes"] = fig_to_div(build_timeseries("mes"), "plot-timeseries", "260px")
    charts["timeseries_trimestre"] = fig_to_div(build_timeseries("trimestre"), "plot-timeseries-trim", "260px")
    charts["timeseries_ano"] = fig_to_div(build_timeseries("ano"), "plot-timeseries-ano", "260px")
    charts["scatter"] = fig_to_div(build_scatter(), "plot-scatter", "300px")
    charts["hbar_mes"] = fig_to_div(build_hbar("mes"), "plot-hbar", "220px")
    charts["hbar_trimestre"] = fig_to_div(build_hbar("trimestre"), "plot-hbar-trim", "220px")
    charts["hbar_ano"] = fig_to_div(build_hbar("ano"), "plot-hbar-ano", "220px")
    charts["receita_seg"] = fig_to_div(build_receita_seg(), "plot-receita-seg", "280px")
    charts["ciclo_mes"] = fig_to_div(build_ciclo("mes"), "plot-ciclo", "280px")
    charts["ciclo_trimestre"] = fig_to_div(build_ciclo("trimestre"), "plot-ciclo-trim", "280px")
    charts["ciclo_ano"] = fig_to_div(build_ciclo("ano"), "plot-ciclo-ano", "280px")
    charts["waterfall_trimestre"] = fig_to_div(build_waterfall(), "plot-waterfall-trim", "260px")
    charts["waterfall_ano"] = fig_to_div(build_waterfall(), "plot-waterfall-ano", "260px")

    return charts


HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Hervller Analytics — Dashboard Financeiro</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400;500&family=IBM+Plex+Sans:wght@300;400;500&display=swap" rel="stylesheet">
{plotly_cdn}
<style>
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
:root{{
--bg:#0B1120;
--card:#111827;
--surface:#1E2D45;
--accent:#00C9A7;
--amber:#F59E0B;
--text:#F1F5F9;
--muted:#94A3B8;
--border:rgba(255,255,255,0.07);
--font-sans:'IBM Plex Sans',sans-serif;
--font-mono:'IBM Plex Mono',monospace;
}}
html,body{{height:100%;background:var(--bg);color:var(--text);font-family:var(--font-sans);font-size:14px;line-height:1.5;-webkit-font-smoothing:antialiased}}
a{{color:inherit;text-decoration:none}}
button{{cursor:pointer;font-family:inherit}}
select{{font-family:inherit}}
.layout{{display:flex;height:100vh;overflow:hidden}}
.sidebar{{width:220px;min-width:220px;background:var(--card);border-right:1px solid var(--border);display:flex;flex-direction:column;padding:0;flex-shrink:0}}
.sidebar-logo{{padding:24px 20px 20px;border-bottom:1px solid var(--border)}}
.sidebar-logo span{{font-family:var(--font-mono);font-weight:500;font-size:15px;letter-spacing:0.12em;color:var(--accent)}}
.sidebar-logo small{{display:block;font-size:10px;font-weight:300;color:var(--muted);letter-spacing:0.08em;margin-top:2px}}
.sidebar-nav{{padding:12px 0;flex:1}}
.nav-section-label{{font-size:10px;font-weight:500;letter-spacing:0.15em;text-transform:uppercase;color:var(--muted);padding:14px 20px 6px}}
.nav-item{{display:flex;align-items:center;gap:10px;padding:9px 20px;font-size:13px;font-weight:400;color:var(--muted);border-left:2px solid transparent;cursor:pointer;transition:color 0.15s,border-color 0.15s,background 0.15s;user-select:none}}
.nav-item svg{{flex-shrink:0;opacity:0.7}}
.nav-item:hover{{color:var(--text);background:rgba(255,255,255,0.03)}}
.nav-item.active{{color:var(--accent);border-left-color:var(--accent);background:rgba(0,201,167,0.06)}}
.nav-item.active svg{{opacity:1}}
.sidebar-footer{{padding:16px 20px;border-top:1px solid var(--border);font-size:11px;color:var(--muted)}}
.main{{flex:1;display:flex;flex-direction:column;overflow:hidden}}
.topbar{{height:56px;min-height:56px;background:var(--card);border-bottom:1px solid var(--border);display:flex;align-items:center;gap:16px;padding:0 24px}}
.topbar-title{{font-size:13px;font-weight:500;color:var(--text);margin-right:8px}}
.topbar-sep{{width:1px;height:20px;background:var(--border)}}
.company-select{{background:var(--surface);border:1px solid var(--border);color:var(--text);font-size:13px;padding:5px 10px;border-radius:4px;appearance:none;-webkit-appearance:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6' fill='none'%3E%3Cpath d='M1 1l4 4 4-4' stroke='%2394A3B8' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 8px center;padding-right:26px}}
.company-select:focus{{outline:none;border-color:var(--accent)}}
.range-btns{{display:flex;gap:4px}}
.range-btn{{background:transparent;border:1px solid var(--border);color:var(--muted);font-size:12px;font-weight:400;padding:4px 12px;border-radius:4px;transition:all 0.15s}}
.range-btn:hover{{border-color:rgba(255,255,255,0.2);color:var(--text)}}
.range-btn.active{{background:var(--accent);border-color:var(--accent);color:#0B1120;font-weight:500}}
.topbar-ts{{margin-left:auto;font-family:var(--font-mono);font-size:11px;color:var(--muted)}}
.topbar-dot{{width:6px;height:6px;border-radius:50%;background:var(--accent);display:inline-block;margin-right:6px;animation:pulse 2s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:0.4}}}}
.content{{flex:1;overflow-y:auto;padding:24px;display:flex;flex-direction:column;gap:20px}}
.content::-webkit-scrollbar{{width:4px}}
.content::-webkit-scrollbar-track{{background:transparent}}
.content::-webkit-scrollbar-thumb{{background:var(--surface);border-radius:2px}}
.section{{display:none}}
.section.active{{display:contents}}
.kpi-row{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}
.kpi-card{{background:var(--card);border:1px solid var(--border);border-top:3px solid var(--accent);padding:18px 20px 16px;position:relative;overflow:hidden}}
.kpi-card::before{{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,201,167,0.04) 0%,transparent 60%);pointer-events:none}}
.kpi-label{{font-size:11px;font-weight:500;letter-spacing:0.12em;text-transform:uppercase;color:var(--muted);margin-bottom:10px}}
.kpi-value{{font-family:var(--font-mono);font-size:28px;font-weight:500;color:var(--text);line-height:1;margin-bottom:10px}}
.kpi-bottom{{display:flex;align-items:center;justify-content:space-between;gap:8px}}
.kpi-delta{{font-size:11px;font-family:var(--font-mono);font-weight:500;padding:2px 8px;border-radius:4px;white-space:nowrap}}
.kpi-delta.up{{background:rgba(0,201,167,0.15);color:#00C9A7}}
.kpi-delta.down{{background:rgba(245,158,11,0.15);color:#F59E0B}}
.kpi-delta.danger{{background:rgba(239,68,68,0.15);color:#EF4444}}
.kpi-sparkline{{flex-shrink:0}}
.grid-2{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}
.grid-2-3{{display:grid;grid-template-columns:3fr 2fr;gap:16px}}
.chart-card{{background:var(--card);border:1px solid var(--border);border-top:3px solid var(--accent);padding:20px;display:flex;flex-direction:column;gap:16px}}
.chart-card.amber-top{{border-top-color:var(--amber)}}
.chart-card.purple-top{{border-top-color:#7C3AED}}
.chart-header{{display:flex;align-items:flex-start;justify-content:space-between;gap:16px}}
.chart-title{{font-size:13px;font-weight:500;color:var(--text)}}
.chart-sub{{font-size:11px;color:var(--muted);margin-top:2px}}
.chart-legend{{display:flex;gap:16px;flex-wrap:wrap}}
.legend-item{{display:flex;align-items:center;gap:6px;font-size:11px;color:var(--muted)}}
.legend-dot{{width:8px;height:8px;border-radius:2px;flex-shrink:0}}
.chart-wrap{{position:relative;flex:1}}
.chart-wrap .plotly-wrap{{width:100%;height:100%}}
.alerts-card{{background:var(--card);border:1px solid var(--border);border-top:3px solid var(--amber);display:flex;flex-direction:column}}
.alerts-header{{padding:18px 20px 14px;border-bottom:1px solid var(--border)}}
.alerts-title{{font-size:13px;font-weight:500;color:var(--text)}}
.alerts-sub{{font-size:11px;color:var(--muted);margin-top:2px}}
.alerts-list{{flex:1;overflow-y:auto}}
.alert-item{{display:flex;align-items:flex-start;gap:12px;padding:14px 20px;border-bottom:1px solid var(--border);transition:background 0.12s}}
.alert-item:last-child{{border-bottom:none}}
.alert-item:hover{{background:rgba(255,255,255,0.02)}}
.alert-bar{{width:3px;min-height:36px;border-radius:2px;flex-shrink:0;align-self:stretch}}
.alert-bar.red{{background:#EF4444}}
.alert-bar.amber{{background:var(--amber)}}
.alert-bar.green{{background:var(--accent)}}
.alert-icon{{flex-shrink:0;margin-top:1px}}
.alert-body{{flex:1;min-width:0}}
.alert-title-text{{font-size:13px;font-weight:500;color:var(--text);margin-bottom:2px}}
.alert-subtitle{{font-size:11px;color:var(--muted);line-height:1.4}}
.alert-time{{font-family:var(--font-mono);font-size:10px;color:var(--muted);white-space:nowrap;margin-top:2px}}
.table-card{{background:var(--card);border:1px solid var(--border);border-top:3px solid var(--accent)}}
.table-header{{padding:18px 20px 14px;border-bottom:1px solid var(--border)}}
.table-title{{font-size:13px;font-weight:500;color:var(--text)}}
.table-sub{{font-size:11px;color:var(--muted);margin-top:2px}}
.data-table{{width:100%;border-collapse:collapse}}
.data-table th{{font-size:10px;font-weight:500;letter-spacing:0.1em;text-transform:uppercase;color:var(--muted);padding:8px 20px;text-align:left;border-bottom:1px solid var(--border)}}
.data-table th:last-child,.data-table td:last-child{{text-align:right}}
.data-table td{{font-size:13px;color:var(--text);padding:10px 20px;border-bottom:1px solid var(--border)}}
.data-table tr:last-child td{{border-bottom:none}}
.data-table tr:hover td{{background:rgba(255,255,255,0.02)}}
.td-mono{{font-family:var(--font-mono);font-size:12px}}
.badge{{display:inline-flex;align-items:center;font-family:var(--font-mono);font-size:10px;padding:2px 7px;border-radius:3px;font-weight:500}}
.badge.ok{{background:rgba(0,201,167,0.12);color:var(--accent)}}
.badge.warn{{background:rgba(245,158,11,0.12);color:var(--amber)}}
.badge.danger{{background:rgba(239,68,68,0.12);color:#EF4444}}
.plotly-chart-container{{width:100%;position:relative}}
.plotly-chart-container .js-plotly-plot{{width:100%!important}}
@media(max-width:1200px){{.kpi-row{{grid-template-columns:repeat(2,1fr)}}.grid-2,.grid-2-3{{grid-template-columns:1fr}}}}
</style>
</head>
<body>
<div class="layout">
  <aside class="sidebar">
    <div class="sidebar-logo">
      <span>HERVLLER</span>
      <small>Analytics</small>
    </div>
    <nav class="sidebar-nav">
      <div class="nav-section-label">Módulos</div>
      <div class="nav-item active" data-section="visao">
        <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><rect x="1" y="1" width="6" height="6" rx="1" stroke="currentColor" stroke-width="1.3"/><rect x="9" y="1" width="6" height="6" rx="1" stroke="currentColor" stroke-width="1.3"/><rect x="1" y="9" width="6" height="6" rx="1" stroke="currentColor" stroke-width="1.3"/><rect x="9" y="9" width="6" height="6" rx="1" stroke="currentColor" stroke-width="1.3"/></svg>
        Visão Geral
      </div>
      <div class="nav-item" data-section="receita">
        <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M2 12l4-4 3 3 5-7" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></svg>
        Receita
      </div>
      <div class="nav-item" data-section="ciclo">
        <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1.3"/><path d="M8 4v4l3 2" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>
        Ciclo Financeiro
      </div>
      <div class="nav-item" data-section="alertas">
        <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M8 1l1.8 5.5H15l-4.6 3.4 1.8 5.5L8 12l-4.2 3.4 1.8-5.5L1 6.5h5.2L8 1z" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/></svg>
        Alertas
      </div>
    </nav>
    <div class="sidebar-footer">v2.4.1 &mdash; mar/2026</div>
  </aside>

  <div class="main">
    <div class="topbar">
      <span class="topbar-title">Painel de Controle</span>
      <div class="topbar-sep"></div>
      <select class="company-select" id="companySelect">
        <option>Grupo Mercantel S.A.</option>
        <option>Distribuidora Nordex Ltda.</option>
        <option>Tecverde Industria ME</option>
        <option>Servcorp Brasil Ltda.</option>
      </select>
      <div class="range-btns">
        <button class="range-btn active" data-range="mes">M&#234;s</button>
        <button class="range-btn" data-range="trimestre">Trimestre</button>
        <button class="range-btn" data-range="ano">Ano</button>
      </div>
      <div class="topbar-ts"><span class="topbar-dot"></span>Atualizado em 18/03/2026 &mdash; 08:42</div>
    </div>

    <div class="content">

      <div class="section active" id="section-visao">
        <div class="kpi-row">
          <div class="kpi-card">
            <div class="kpi-label">Receita Bruta</div>
            <div class="kpi-value">R$ 4,2M</div>
            <div class="kpi-bottom">
              <span class="kpi-delta up">+8,3% vs mai/24</span>
              {spark_receita}
            </div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">Margem EBITDA</div>
            <div class="kpi-value">21,4%</div>
            <div class="kpi-bottom">
              <span class="kpi-delta up">+1,2pp vs mai/24</span>
              {spark_ebitda}
            </div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">Inadimpl&#234;ncia</div>
            <div class="kpi-value">3,1%</div>
            <div class="kpi-bottom">
              <span class="kpi-delta danger">+0,4pp vs mai/24</span>
              {spark_inadimp}
            </div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">Ciclo Financeiro</div>
            <div class="kpi-value">38 dias</div>
            <div class="kpi-bottom">
              <span class="kpi-delta down">-3d vs mai/24</span>
              {spark_ciclo}
            </div>
          </div>
        </div>

        <div class="grid-2">
          <div class="chart-card" id="card-waterfall">
            <div class="chart-header">
              <div>
                <div class="chart-title">Demonstrativo de Resultado</div>
                <div class="chart-sub">Decomposi&#231;&#227;o Receita &#8594; EBITDA</div>
              </div>
              <div class="chart-legend">
                <div class="legend-item"><div class="legend-dot" style="background:#00C9A7"></div>Positivo</div>
                <div class="legend-item"><div class="legend-dot" style="background:#F59E0B"></div>Dedu&#231;&#245;es</div>
                <div class="legend-item"><div class="legend-dot" style="background:#334155"></div>Resultado</div>
              </div>
            </div>
            <div class="plotly-chart-container" id="wrap-waterfall">
              {chart_waterfall}
            </div>
          </div>

          <div class="chart-card purple-top" id="card-timeseries">
            <div class="chart-header">
              <div>
                <div class="chart-title">Evolu&#231;&#227;o Mensal</div>
                <div class="chart-sub">Receita, Custo e EBITDA &mdash; 12 meses</div>
              </div>
              <div class="chart-legend">
                <div class="legend-item"><div class="legend-dot" style="background:#00C9A7"></div>Receita</div>
                <div class="legend-item"><div class="legend-dot" style="background:#F59E0B"></div>Custo</div>
                <div class="legend-item"><div class="legend-dot" style="background:#7C3AED"></div>EBITDA</div>
              </div>
            </div>
            <div class="plotly-chart-container" id="wrap-timeseries">
              {chart_timeseries_mes}
              <div id="wrap-timeseries-trim" style="display:none">{chart_timeseries_trimestre}</div>
              <div id="wrap-timeseries-ano" style="display:none">{chart_timeseries_ano}</div>
            </div>
          </div>
        </div>

        <div class="grid-2-3">
          <div class="chart-card amber-top" id="card-scatter">
            <div class="chart-header">
              <div>
                <div class="chart-title">PMR vs Inadimpl&#234;ncia por Cliente</div>
                <div class="chart-sub">Tamanho = volume de receita</div>
              </div>
              <div class="chart-legend">
                <div class="legend-item"><div class="legend-dot" style="background:#00C9A7"></div>Q1 &mdash; baixo risco</div>
                <div class="legend-item"><div class="legend-dot" style="background:#EF4444"></div>Q4 &mdash; alto risco</div>
              </div>
            </div>
            <div class="plotly-chart-container">
              {chart_scatter}
            </div>
          </div>

          <div style="display:flex;flex-direction:column;gap:16px">
            <div class="chart-card" id="card-hbar">
              <div class="chart-header">
                <div>
                  <div class="chart-title">Margem por Linha de Produto</div>
                  <div class="chart-sub">Margem bruta %</div>
                </div>
              </div>
              <div class="plotly-chart-container" id="wrap-hbar">
                {chart_hbar_mes}
                <div id="wrap-hbar-trim" style="display:none">{chart_hbar_trimestre}</div>
                <div id="wrap-hbar-ano" style="display:none">{chart_hbar_ano}</div>
              </div>
            </div>

            <div class="alerts-card">
              <div class="alerts-header">
                <div class="alerts-title">Alertas Operacionais</div>
                <div class="alerts-sub">&#218;ltimas 24 horas</div>
              </div>
              <div class="alerts-list" id="alertsList"></div>
            </div>
          </div>
        </div>
      </div>

      <div class="section" id="section-receita">
        <div class="kpi-row">
          <div class="kpi-card">
            <div class="kpi-label">Receita Bruta</div>
            <div class="kpi-value">R$ 4,2M</div>
            <div class="kpi-bottom"><span class="kpi-delta up">+8,3% vs mai/24</span></div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">Ticket M&#233;dio</div>
            <div class="kpi-value">R$ 12,4k</div>
            <div class="kpi-bottom"><span class="kpi-delta up">+2,1% vs mai/24</span></div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">Clientes Ativos</div>
            <div class="kpi-value">339</div>
            <div class="kpi-bottom"><span class="kpi-delta up">+18 vs mai/24</span></div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">% Recorrente</div>
            <div class="kpi-value">67,2%</div>
            <div class="kpi-bottom"><span class="kpi-delta up">+3,4pp vs mai/24</span></div>
          </div>
        </div>
        <div class="chart-card">
          <div class="chart-header">
            <div>
              <div class="chart-title">Receita por Segmento de Cliente</div>
              <div class="chart-sub">Acumulado no per&#237;odo selecionado</div>
            </div>
          </div>
          <div class="plotly-chart-container">
            {chart_receita_seg}
          </div>
        </div>
        <div class="table-card">
          <div class="table-header">
            <div class="table-title">Top 10 Clientes por Receita</div>
            <div class="table-sub">Per&#237;odo: mar/2026</div>
          </div>
          <table class="data-table">
            <thead><tr><th>Cliente</th><th>Segmento</th><th>Receita</th><th>Inadimp.</th><th>Status</th></tr></thead>
            <tbody id="tbodyReceita"></tbody>
          </table>
        </div>
      </div>

      <div class="section" id="section-ciclo">
        <div class="kpi-row">
          <div class="kpi-card" style="border-top-color:var(--amber)">
            <div class="kpi-label">Ciclo Financeiro</div>
            <div class="kpi-value">38 dias</div>
            <div class="kpi-bottom"><span class="kpi-delta down">-3d vs mai/24</span></div>
          </div>
          <div class="kpi-card" style="border-top-color:var(--amber)">
            <div class="kpi-label">PMR M&#233;dio</div>
            <div class="kpi-value">31 dias</div>
            <div class="kpi-bottom"><span class="kpi-delta up">-2d vs mai/24</span></div>
          </div>
          <div class="kpi-card" style="border-top-color:var(--amber)">
            <div class="kpi-label">PME M&#233;dio</div>
            <div class="kpi-value">22 dias</div>
            <div class="kpi-bottom"><span class="kpi-delta down">+1d vs mai/24</span></div>
          </div>
          <div class="kpi-card" style="border-top-color:var(--amber)">
            <div class="kpi-label">PMP M&#233;dio</div>
            <div class="kpi-value">15 dias</div>
            <div class="kpi-bottom"><span class="kpi-delta up">-2d vs mai/24</span></div>
          </div>
        </div>
        <div class="chart-card">
          <div class="chart-header">
            <div>
              <div class="chart-title">Evolu&#231;&#227;o do Ciclo Financeiro</div>
              <div class="chart-sub">PMR, PME e PMP &mdash; 12 meses</div>
            </div>
            <div class="chart-legend">
              <div class="legend-item"><div class="legend-dot" style="background:#00C9A7"></div>PMR</div>
              <div class="legend-item"><div class="legend-dot" style="background:#F59E0B"></div>PME</div>
              <div class="legend-item"><div class="legend-dot" style="background:#7C3AED"></div>PMP</div>
            </div>
          </div>
          <div class="plotly-chart-container" id="wrap-ciclo">
            {chart_ciclo_mes}
            <div id="wrap-ciclo-trim" style="display:none">{chart_ciclo_trimestre}</div>
            <div id="wrap-ciclo-ano" style="display:none">{chart_ciclo_ano}</div>
          </div>
        </div>
      </div>

      <div class="section" id="section-alertas">
        <div class="kpi-row">
          <div class="kpi-card" style="border-top-color:#EF4444">
            <div class="kpi-label">Alertas Cr&#237;ticos</div>
            <div class="kpi-value" style="color:#EF4444">3</div>
            <div class="kpi-bottom"><span class="kpi-delta danger">Requer a&#231;&#227;o imediata</span></div>
          </div>
          <div class="kpi-card" style="border-top-color:var(--amber)">
            <div class="kpi-label">Alertas de Aten&#231;&#227;o</div>
            <div class="kpi-value" style="color:var(--amber)">7</div>
            <div class="kpi-bottom"><span class="kpi-delta down">Monitoramento ativo</span></div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">Alertas Resolvidos</div>
            <div class="kpi-value" style="color:var(--accent)">14</div>
            <div class="kpi-bottom"><span class="kpi-delta up">&#218;ltimas 48h</span></div>
          </div>
          <div class="kpi-card">
            <div class="kpi-label">SLA M&#233;dio Resolu&#231;&#227;o</div>
            <div class="kpi-value">4,2h</div>
            <div class="kpi-bottom"><span class="kpi-delta up">-1,1h vs m&#234;s ant.</span></div>
          </div>
        </div>
        <div class="alerts-card" style="border-top:3px solid #EF4444">
          <div class="alerts-header">
            <div class="alerts-title">Todos os Alertas</div>
            <div class="alerts-sub">Ordenado por criticidade</div>
          </div>
          <div class="alerts-list" id="alertsListFull"></div>
        </div>
      </div>

    </div>
  </div>
</div>
<script>
(function(){{
const alertsData=[
{{type:'red',icon:`<svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M8 2l6 12H2L8 2z" stroke="#EF4444" stroke-width="1.3" stroke-linejoin="round"/><path d="M8 6v4M8 11.5v.5" stroke="#EF4444" stroke-width="1.3" stroke-linecap="round"/></svg>`,title:'Inadimpl&#234;ncia acima do limite',sub:'Varejo Maxiponto &mdash; 6,1% (limite: 5,0%)',time:'hoje 07:14'}},
{{type:'amber',icon:`<svg width="16" height="16" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6" stroke="#F59E0B" stroke-width="1.3"/><path d="M8 5v3.5M8 10.5v.5" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round"/></svg>`,title:'PMR elevado em 3 clientes',sub:'Transporte Velox, Grupo Alvorada, Pharma Distribuidora',time:'hoje 06:50'}},
{{type:'amber',icon:`<svg width="16" height="16" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6" stroke="#F59E0B" stroke-width="1.3"/><path d="M8 5v3.5M8 10.5v.5" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round"/></svg>`,title:'Margem bruta abaixo de 28%',sub:'Gest&#227;o Tribut&#225;ria &mdash; 28,0% (meta: 30,0%)',time:'ontem 22:30'}},
{{type:'green',icon:`<svg width="16" height="16" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6" stroke="#00C9A7" stroke-width="1.3"/><path d="M5 8l2 2 4-4" stroke="#00C9A7" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></svg>`,title:'Ciclo financeiro atingiu meta',sub:'38 dias &mdash; meta de 40 dias cumprida',time:'ontem 18:00'}},
{{type:'red',icon:`<svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M8 2l6 12H2L8 2z" stroke="#EF4444" stroke-width="1.3" stroke-linejoin="round"/><path d="M8 6v4M8 11.5v.5" stroke="#EF4444" stroke-width="1.3" stroke-linecap="round"/></svg>`,title:'T&#237;tulo vencido sem provis&#227;o',sub:'Com&#233;rcio Esta&#231;&#227;o &mdash; R$ 84.200 em aberto',time:'ontem 14:22'}},
{{type:'green',icon:`<svg width="16" height="16" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6" stroke="#00C9A7" stroke-width="1.3"/><path d="M5 8l2 2 4-4" stroke="#00C9A7" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/></svg>`,title:'Faturamento mensal aprovado',sub:'Nota fiscal eletr&#244;nica emitida &mdash; R$ 4.200.000',time:'ontem 12:05'}},
{{type:'amber',icon:`<svg width="16" height="16" viewBox="0 0 16 16" fill="none"><circle cx="8" cy="8" r="6" stroke="#F59E0B" stroke-width="1.3"/><path d="M8 5v3.5M8 10.5v.5" stroke="#F59E0B" stroke-width="1.3" stroke-linecap="round"/></svg>`,title:'Renegocia&#231;&#227;o pendente',sub:'Frig. Campal &mdash; proposta expirada em 15/03',time:'ontem 09:40'}}
];
function renderAlerts(id,items){{
const el=document.getElementById(id);
if(!el)return;
el.innerHTML=items.map(a=>`<div class="alert-item"><div class="alert-bar ${{a.type}}"></div><div class="alert-icon">${{a.icon}}</div><div class="alert-body"><div class="alert-title-text">${{a.title}}</div><div class="alert-subtitle">${{a.sub}}</div><div class="alert-time">${{a.time}}</div></div></div>`).join('');
}}
renderAlerts('alertsList',alertsData.slice(0,4));
renderAlerts('alertsListFull',alertsData);

const topClients=[
{{name:'Metal&#250;rgica Forjatel',seg:'Ind&#250;stria',rev:'R$ 720k',inadimp:'1,1%',status:'ok'}},
{{name:'Grupo Mercantel',seg:'Servi&#231;os',rev:'R$ 780k',inadimp:'2,4%',status:'ok'}},
{{name:'Grupo Alvorada',seg:'Varejo',rev:'R$ 920k',inadimp:'4,5%',status:'warn'}},
{{name:'Transporte Velox',seg:'Log&#237;stica',rev:'R$ 740k',inadimp:'5,1%',status:'warn'}},
{{name:'Varejo Maxiponto',seg:'Varejo',rev:'R$ 1,05M',inadimp:'6,1%',status:'danger'}},
{{name:'Tecverde Ind.',seg:'Ind&#250;stria',rev:'R$ 640k',inadimp:'3,8%',status:'warn'}},
{{name:'Servcorp Brasil',seg:'Servi&#231;os',rev:'R$ 820k',inadimp:'3,1%',status:'warn'}},
{{name:'Pharma Distribuidora',seg:'Sa&#250;de',rev:'R$ 560k',inadimp:'5,6%',status:'danger'}},
{{name:'Atacado Nordex',seg:'Atacado',rev:'R$ 560k',inadimp:'2,0%',status:'ok'}},
{{name:'Distribuidora Carvex',seg:'Varejo',rev:'R$ 480k',inadimp:'1,6%',status:'ok'}}
];
const tbody=document.getElementById('tbodyReceita');
if(tbody){{
  tbody.innerHTML=topClients.map(c=>`<tr><td>${{c.name}}</td><td style="color:var(--muted)">${{c.seg}}</td><td class="td-mono">${{c.rev}}</td><td class="td-mono">${{c.inadimp}}</td><td><span class="badge ${{c.status}}">${{c.status==='ok'?'Regular':c.status==='warn'?'Aten&#231;&#227;o':'Cr&#237;tico'}}</span></td></tr>`).join('');
}}

document.querySelectorAll('.nav-item').forEach(item=>{{
  item.addEventListener('click',()=>{{
    document.querySelectorAll('.nav-item').forEach(n=>n.classList.remove('active'));
    item.classList.add('active');
    const sec=item.dataset.section;
    document.querySelectorAll('.section').forEach(s=>s.classList.remove('active'));
    document.getElementById('section-'+sec).classList.add('active');
  }});
}});

const rangeMap={{
  mes:{{ts:'plot-timeseries',tsTrim:'wrap-timeseries-trim',tsAno:'wrap-timeseries-ano',hbar:'plot-hbar',hbarTrim:'wrap-hbar-trim',hbarAno:'wrap-hbar-ano',ciclo:'plot-ciclo',cicloTrim:'wrap-ciclo-trim',cicloAno:'wrap-ciclo-ano'}},
}};

function switchRange(range){{
  const ids={{
    mes:{{ts0:'plot-timeseries',ts1:'wrap-timeseries-trim',ts2:'wrap-timeseries-ano',hb0:'plot-hbar',hb1:'wrap-hbar-trim',hb2:'wrap-hbar-ano',cf0:'plot-ciclo',cf1:'wrap-ciclo-trim',cf2:'wrap-ciclo-ano'}},
    trimestre:{{ts0:'wrap-timeseries-trim',ts1:'plot-timeseries',ts2:'wrap-timeseries-ano',hb0:'wrap-hbar-trim',hb1:'plot-hbar',hb2:'wrap-hbar-ano',cf0:'wrap-ciclo-trim',cf1:'plot-ciclo',cf2:'wrap-ciclo-ano'}},
    ano:{{ts0:'wrap-timeseries-ano',ts1:'plot-timeseries',ts2:'wrap-timeseries-trim',hb0:'wrap-hbar-ano',hb1:'plot-hbar',hb2:'wrap-hbar-trim',cf0:'wrap-ciclo-ano',cf1:'plot-ciclo',cf2:'wrap-ciclo-trim'}},
  }};
  const m=ids[range];
  ['ts0','hb0','cf0'].forEach(k=>{{const el=document.getElementById(m[k]);if(el)el.style.display='block'}});
  ['ts1','ts2','hb1','hb2','cf1','cf2'].forEach(k=>{{const el=document.getElementById(m[k]);if(el)el.style.display='none'}});
}}

document.querySelectorAll('.range-btn').forEach(btn=>{{
  btn.addEventListener('click',()=>{{
    document.querySelectorAll('.range-btn').forEach(b=>b.classList.remove('active'));
    btn.classList.add('active');
    const range=btn.dataset.range;
    const targets={{
      mes:{{show:['plot-timeseries','plot-hbar','plot-ciclo'],hide:['wrap-timeseries-trim','wrap-timeseries-ano','wrap-hbar-trim','wrap-hbar-ano','wrap-ciclo-trim','wrap-ciclo-ano']}},
      trimestre:{{show:['wrap-timeseries-trim','wrap-hbar-trim','wrap-ciclo-trim'],hide:['plot-timeseries','wrap-timeseries-ano','plot-hbar','wrap-hbar-ano','plot-ciclo','wrap-ciclo-ano']}},
      ano:{{show:['wrap-timeseries-ano','wrap-hbar-ano','wrap-ciclo-ano'],hide:['plot-timeseries','wrap-timeseries-trim','plot-hbar','wrap-hbar-trim','plot-ciclo','wrap-ciclo-trim']}},
    }};
    const t=targets[range];
    t.show.forEach(id=>{{const el=document.getElementById(id);if(el){{el.style.opacity='0';el.style.display='block';setTimeout(()=>{{el.style.transition='opacity 0.2s';el.style.opacity='1'}},10);}}}});
    t.hide.forEach(id=>{{const el=document.getElementById(id);if(el){{el.style.opacity='0';setTimeout(()=>{{el.style.display='none'}},200);}}}});
  }});
}});
}})();
</script>
</body>
</html>
"""


def generate():
    charts = build_all_chart_divs()

    spark_receita = sparkline_svg([3400,3520,3600,3750,3820,3900,3980,4050,4100,4050,4100,4200], "#00C9A7")
    spark_ebitda  = sparkline_svg([18.2,18.6,19.1,19.4,19.8,20.1,20.6,21.0,21.1,20.8,21.0,21.4], "#00C9A7")
    spark_inadimp = sparkline_svg([2.3,2.4,2.5,2.6,2.7,2.6,2.8,2.9,3.0,2.9,3.0,3.1], "#EF4444")
    spark_ciclo   = sparkline_svg([43,42,41,41,40,40,39,39,39,38,38,38], "#F59E0B")

    html = HTML_TEMPLATE.format(
        plotly_cdn=get_plotly_cdn(),
        spark_receita=spark_receita,
        spark_ebitda=spark_ebitda,
        spark_inadimp=spark_inadimp,
        spark_ciclo=spark_ciclo,
        chart_waterfall=charts["waterfall"],
        chart_timeseries_mes=charts["timeseries_mes"],
        chart_timeseries_trimestre=charts["timeseries_trimestre"],
        chart_timeseries_ano=charts["timeseries_ano"],
        chart_scatter=charts["scatter"],
        chart_hbar_mes=charts["hbar_mes"],
        chart_hbar_trimestre=charts["hbar_trimestre"],
        chart_hbar_ano=charts["hbar_ano"],
        chart_receita_seg=charts["receita_seg"],
        chart_ciclo_mes=charts["ciclo_mes"],
        chart_ciclo_trimestre=charts["ciclo_trimestre"],
        chart_ciclo_ano=charts["ciclo_ano"],
    )

    output = "/home/muller/Documentos/post_linkedin/controladoria_de_PMEs/dashboard.html"
    with open(output, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Dashboard gerado: {output}")


if __name__ == "__main__":
    generate()
