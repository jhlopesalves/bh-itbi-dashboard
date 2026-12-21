"""Portuguese string table for figures, labels and manifest metadata."""

from bh_itbi.config import COMPARISON_PROBABILITIES, QUARTILE_PROBABILITIES

_IQR = f"P{round(100 * QUARTILE_PROBABILITIES[0])}–P{round(100 * QUARTILE_PROBABILITIES[-1])}"
_OUTER = (
    f"P{round(100 * COMPARISON_PROBABILITIES[0])}–P{round(100 * COMPARISON_PROBABILITIES[-1])}"
)

PT_STRINGS: dict[str, str] = {
    # Manifest and section/figure navigation labels
    "manifest.name": "Painel do Mercado Residencial de Belo Horizonte",
    "source.itbi": (
        "Os dados são provenientes dos registros oficiais de ITBI da Prefeitura de Belo "
        "Horizonte (CC BY 4.0), tratados e disponibilizados no conjunto de dados {dataset}, "
        "no Hugging Face."
    ),
    "source.basemap": (
        "O mapa base usa camadas da Prefeitura de Belo Horizonte e da Prodabel, "
        "publicadas no BHMap (CC BY 4.0)."
    ),
    "section.overview": "Panorama",
    "section.models": "Modelos",
    "section.diagnostics": "Diagnósticos",
    "figure.map.label": "Mapa",
    "figure.distribution.label": "Distribuição",
    "figure.monthly_trend.label": "Tendência mensal",
    "figure.neighbourhoods.label": "Bairros",
    "figure.trajectories.label": "Trajetórias",
    "figure.hedonic_index.label": "Índice hedônico",
    "figure.robustness.label": "Robustez",
    "figure.trajectory_patterns.label": "Padrões de trajetória",
    "figure.tax_base.label": "Base de cálculo",
    "figure.round_values.label": "Valores redondos",
    "figure.building_age.label": "Idade",
    "figure.distance.label": "Distância",
    # Shared figure terms
    "shared.type.apartment": "Apartamentos",
    "shared.type.house": "Casas",
    "shared.all_types": "Apartamentos e casas",
    "shared.city_name": "Belo Horizonte",
    "shared.city_reference": "Referência municipal",
    "shared.unknown_neighbourhood": "Bairro não informado",
    "shared.real_price_axis": "R$/m² (IPCA)",
    "shared.transactions_axis": "Transações",
    "shared.transactions_hover": "<br>Transações: %{customdata[1]}",
    "shared.composition.neighbourhood": "Bairro",
    "shared.composition.area": "Área",
    "shared.composition.age_band": "Faixa de idade",
    "shared.composition.property_type": "Tipo",
    "shared.composition.quarter": "Trimestre",
    "shared.age.new": "Até {high} anos / na planta",
    "shared.age.3_10": "{low} a {high} anos",
    "shared.age.11_25": "{low} a {high} anos",
    "shared.age.26_plus": "{low} anos ou mais",
    "shared.loading": "Carregando dados…",
    # Overview: map
    "overview.map.title": "Distribuição espacial do valor declarado",
    "overview.map.subtitle": (
        "Cor: valor declarado real por m² (IPCA), em escala fixa para todo o período. "
        "Área do marcador: área construída, em escala fixa. "
        "Um clique filtra pelo bairro informado no registro."
    ),
    "overview.map.static_caption": (
        "Cor: valor declarado real por m² (IPCA), em escala fixa para todo o período. "
        "Área do marcador: área construída, em escala fixa."
    ),
    "overview.map.colorbar_title": "R$/m²<br>real",
    "overview.map.hover": (
        "<b>%{customdata[1]}</b><br>%{customdata[2]}"
        "<br>Valor declarado real: R$ %{marker.color:,.0f}/m²"
        "<br>Área construída: %{customdata[3]} m²"
        "<br>%{customdata[4]}<extra></extra>"
    ),
    "overview.map.empty": "Sem registros neste recorte que atendam aos critérios do mapa.",
    # Overview: distribution
    "overview.distribution.title": "Distribuição dos valores",
    "overview.distribution.subtitle": (
        "Todas as observações válidas, sem truncamento das caudas."
    ),
    "overview.distribution.x_axis": "R$ (escala logarítmica)",
    "overview.distribution.metric.price_per_m2_brl_real": "Valor declarado real (R$/m²)",
    "overview.distribution.metric.price_per_m2_brl": "Valor declarado nominal (R$/m²)",
    "overview.distribution.metric.value_declared_brl": "Valor declarado nominal (R$)",
    "overview.distribution.hover": (
        "%{customdata[0]} a %{customdata[1]}<br>Transações: %{y:,.0f}"
        "<extra>%{fullData.name}</extra>"
    ),
    "overview.distribution.empty": "São necessários ao menos {minimum} valores válidos.",
    # Overview: monthly trend
    "overview.trend.title": "Evolução mensal do valor real",
    "overview.trend.subtitle": (
        "Mediana e intervalo interquartil (" + _IQR + "), corrigidos pelo IPCA. "
        "Mínimo de {minimum} transações por mês e tipo."
    ),
    "overview.trend.reference_name": "BH ({label})",
    "overview.trend.hover": (
        "<b>%{customdata[0]}</b><br>Mediana: R$ %{y:,.0f}/m²"
        "<br>" + _IQR + ": %{customdata[2]} a %{customdata[3]}"
        "<br>Transações: %{customdata[1]}<extra>%{fullData.name}</extra>"
    ),
    "overview.trend.reference_hover": (
        "%{customdata[0]}<br>BH: R$ %{y:,.0f}/m²"
        "<br>Transações: %{customdata[1]}<extra>%{fullData.name}</extra>"
    ),
    "overview.trend.empty": (
        "São necessárias {minimum} transações por mês e tipo.<br>Amplie o recorte."
    ),
    # Overview: neighbourhood comparison
    "overview.comparison.title": "Comparação entre bairros",
    "overview.comparison.subtitle": (
        "Distribuição do preço por m² em cada bairro. Faixa escura: " + _IQR + "; "
        "linha clara: mediana. Escala de densidade comum a todos os bairros."
    ),
    "overview.comparison.interval_subtitle": (
        "Ponto: mediana. Faixa escura: " + _IQR + ". Faixa clara: " + _OUTER + "."
    ),
    "overview.comparison.x_axis": "R$/m², valores reais (IPCA {ipca_base}), escala log",
    "overview.comparison.city_median_label": "mediana da cidade",
    "overview.comparison.median_word": "mediana",
    "overview.comparison.summary_suffix": "(n < {minimum}: resumo)",
    "overview.comparison.aria_label": "Distribuição do preço por m² por bairro",
    "overview.comparison.tooltip_transactions": "Transações: {count}",
    "overview.comparison.tooltip_median": "Mediana",
    "overview.comparison.empty": (
        "São necessárias {minimum} transações por bairro. Amplie o recorte."
    ),
    # Overview: quarterly trajectories
    "overview.trajectories.title": "Trajetórias trimestrais por bairro",
    "overview.trajectories.subtitle": (
        "Medianas reais por trimestre, com referência municipal. Mínimo de "
        "{quarter_minimum} transações por bairro e trimestre; "
        "{city_minimum} para a referência de BH."
    ),
    "overview.trajectories.hover": (
        "%{customdata[0]}<br>Mediana: R$ %{y:,.0f}/m²"
        "<br>Transações: %{customdata[1]}<extra>%{fullData.name}</extra>"
    ),
    "overview.trajectories.city_hover": (
        "%{customdata[0]}<br>BH: R$ %{y:,.0f}/m²"
        "<br>Transações: %{customdata[1]}<extra>Referência municipal</extra>"
    ),
    # Models: hedonic index
    "models.hedonic.title": "Preço ajustado, média bruta e o que separa as duas",
    "models.hedonic.subtitle": (
        "Apartamentos e casas, escala log ({base_quarter} = {base_index}). Faixas: "
        "contribuição de cada característica observada para a diferença entre "
        "a média bruta e o índice (log × {scale})."
    ),
    "models.hedonic.index_label": "Índice hedônico",
    "models.hedonic.ci_label": "IC {percent}%",
    "models.hedonic.index_trace": "Índice hedônico (IC {percent}%)",
    "models.hedonic.raw_trace": "Média bruta",
    "models.hedonic.hover_header": (
        "<b>%{{customdata[0]}}</b><br>{index_label}: %{{customdata[1]}}"
        "<br>{ci_label}: %{{customdata[2]}} a %{{customdata[3]}}"
        "<br>{raw_label}: %{{customdata[4]}}<br><br>Composição (log × 100)"
    ),
    # Models: robustness
    "models.robustness.title": "O índice de preços sob quatro especificações",
    "models.robustness.caption": (
        "Índice trimestral sob quatro especificações ({base_quarter} = {base_index}). "
        "A faixa sombreada é o intervalo de {ci} do índice publicado."
    ),
    "models.robustness.baseline": "Publicado",
    "models.robustness.price_floor_1000": "Piso {price}/m²",
    "models.robustness.huber_year": "Huber",
    "models.robustness.ratio_floor_050": "Declarado/base ≥ {ratio}",
    # Models: trajectory patterns
    "models.patterns.title": "Padrões de trajetória por bairro",
    "models.patterns.subtitle": (
        "Apartamentos, valor real por m² ajustado por área e idade do imóvel, "
        "medianas por biênio. {neighbourhoods} bairros com ao menos "
        "{period_minimum} registros em cada biênio "
        "({base_index} = média do próprio bairro em {start_year}–{end_year})."
    ),
    "models.patterns.falling": "Queda e estabilização",
    "models.patterns.stable": "Estáveis",
    "models.patterns.rising": "Alta recente",
    "models.patterns.counts": "{size} bairros ({firm} firmes, {borderline} de fronteira)",
    "models.patterns.member_hover": (
        "<b>%{fullData.name}</b><br>%{x}: %{y:.1f}"
        "<br>No mesmo padrão em %{customdata:.0%} das reamostragens<extra></extra>"
    ),
    "models.patterns.centre_hover": (
        "Centro do padrão<br>%{x}: %{y:.1f}<br>"
        "8 de cada 10 reamostragens: %{customdata[0]:.1f} a %{customdata[1]:.1f}<extra></extra>"
    ),
    # Diagnostics: tax base
    "diagnostics.tax.title": "Valor declarado frente à base de cálculo",
    "diagnostics.tax.subtitle": (
        "Parcela trimestral de transações com valor declarado inferior "
        "à base de cálculo do ITBI. Base positiva; "
        "mínimo de {minimum} por trimestre e tipo."
    ),
    "diagnostics.tax.y_axis": "Parcela das transações",
    "diagnostics.tax.milestone.stj": "Tema 1113 (STJ)",
    "diagnostics.tax.milestone.law": "Lei 11.530",
    "diagnostics.tax.milestone.decree": "Decreto 18.735",
    "diagnostics.tax.hover": (
        "%{customdata[0]}<br>Abaixo da base: %{y:.1%}"
        "<br>Transações: %{customdata[1]}<extra>%{fullData.name}</extra>"
    ),
    "diagnostics.tax.empty": (
        "São necessárias {minimum} transações com base válida<br>por trimestre e tipo."
    ),
    # Diagnostics: round values
    "diagnostics.heaping.title": "Concentração em valores redondos",
    "diagnostics.heaping.subtitle": (
        "Recorte ∩ {start_year}–{end_year}, {min_value} a {max_value}, "
        "faixas centradas a cada {bin_width}."
    ),
    "diagnostics.heaping.static_caption": (
        "{start_year}–{end_year}, {min_value} a {max_value}, "
        "faixas centradas a cada {bin_width}."
    ),
    "diagnostics.heaping.x_axis": "Valor declarado nominal (R$)",
    "diagnostics.heaping.other_bins": "Demais faixas",
    "diagnostics.heaping.round_bins": "Perto de múltiplos de {multiple}",
    "diagnostics.heaping.hover": (
        "Faixa centrada em R$ %{x:,.0f}<br>Transações: %{y:,.0f}<extra></extra>"
    ),
    "diagnostics.heaping.empty": (
        "Sem amostra suficiente na janela de {start_year}–{end_year}<br>"
        "e de {min_value} a {max_value}."
    ),
    # Diagnostics: building age
    "diagnostics.age.title": "Valor real por idade da construção",
    "diagnostics.age.subtitle_houses": "O tipo de imóvel selecionado não inclui apartamentos.",
    "diagnostics.age.subtitle_outside": (
        "Apartamentos, janela de {start_year}–{end_year} fora do período selecionado."
    ),
    "diagnostics.age.subtitle_population": "Apartamentos",
    "diagnostics.age.subtitle_population_filtered": "Apartamentos nos bairros selecionados",
    "diagnostics.age.subtitle_base": (
        "{population}, {period}, diferença em relação a imóveis com {reference}."
    ),
    "diagnostics.age.subtitle_adjusted": (
        " Teal: diferença ajustada por bairro, área e trimestre. "
        "Segmentos: quanto a composição acrescenta até a diferença observada."
    ),
    "diagnostics.age.reference_label": "referência",
    "diagnostics.age.observed_label": "observado",
    "diagnostics.age.adjusted_label": "ajustado",
    "diagnostics.age.ci_label": "IC {percent}%",
    "diagnostics.age.legend_aria": "Composição",
    "diagnostics.age.svg_aria": "Diferenças de valor real por faixa de idade da construção",
    "diagnostics.age.tooltip_transactions": "Transações: {count}",
    "diagnostics.age.tooltip_mean": "Média geométrica observada: {mean}/m²",
    "diagnostics.age.tooltip_observed": "Diferença observada: {value}",
    "diagnostics.age.tooltip_adjusted": "Diferença ajustada: {value}",
    "diagnostics.age.tooltip_ci": "IC {percent}%: {lower} a {upper}",
    "diagnostics.age.tooltip_contribution": "Contribuição (log × 100)",
    "diagnostics.age.empty": (
        "Sem apartamentos elegíveis no recorte de {start_year}–{end_year}."
    ),
    "diagnostics.age.few_neighbourhoods": (
        "Ajuste indisponível: a seleção tem menos de {minimum} bairros."
    ),
    "diagnostics.age.unidentified": (
        "Ajuste indisponível: a seleção não identifica todos os efeitos."
    ),
    "diagnostics.age.missing_reference": (
        "São necessárias {minimum} transações na faixa de referência ({reference})."
    ),
    # Diagnostics: distance
    "diagnostics.distance.title": "Valor real por distância à Praça Sete",
    "diagnostics.distance.subtitle": (
        "Apartamentos, valores reais, faixas de {width} km, até {max_km} km. "
        "Mínimo de {minimum} por faixa e período."
    ),
    "diagnostics.distance.x_axis": "Distância em linha reta da Praça Sete (km)",
    "diagnostics.distance.hover": (
        "%{customdata[0]}–%{customdata[1]} km<br>Mediana: R$ %{y:,.0f}/m²"
        "<br>Transações: %{customdata[2]}<extra>%{fullData.name}</extra>"
    ),
    "diagnostics.distance.empty": (
        "São necessários {minimum} apartamentos por faixa de {width} km<br>"
        "e período, com localização de face."
    ),
    # Manifest alt texts (every number is filled in by the export from the data)
    "alt.map": (
        "Mapa de Belo Horizonte, sobre o contorno dos bairros, com {shown} centroides de "
        "face de quadra dimensionados pela área construída e coloridos pelo valor declarado "
        "real por m² na escala Viridis, de {lower} ou menos a {upper} ou mais."
    ),
    "alt.distribution": (
        "Histograma sobreposto, em escala logarítmica, do valor declarado real por m² de "
        "{span}: {series}. Linhas verticais pontilhadas marcam as medianas. Todas as "
        "observações válidas são mantidas, sem corte nas caudas."
    ),
    "alt.distribution.series": "{label} ({count} registros, mediana de {median})",
    "alt.trend": (
        "Séries mensais de {span} da mediana e da faixa interquartil (" + _IQR + ") do valor "
        "declarado real por m². {series}."
    ),
    "alt.trend.series": "{label}: mediana entre {low} e {high}, com {last} em {month}",
    "alt.neighbourhoods": (
        "Curvas de densidade, em escala logarítmica, do valor declarado real por m² "
        "({period}) em {count} bairros de referência, ordenados pela mediana e comparados "
        "à mediana da cidade, {city}: {series}. Cada curva marca a faixa "
        + _IQR
        + " e a mediana."
    ),
    "alt.neighbourhoods.series": "{name} ({median})",
    "alt.trajectories": (
        "Séries trimestrais de {span} da mediana do valor declarado real por m² em "
        "{names}, comparadas à linha tracejada de Belo Horizonte. Faixa das medianas "
        "trimestrais: {series}."
    ),
    "alt.trajectories.series": "{name}, de {low} a {high}",
    "alt.hedonic": (
        "Gráfico de linhas, em escala logarítmica, de {span} ({base_quarter} = "
        "{base_index}), que compara o índice hedônico de apartamentos e casas, com o "
        "intervalo de {ci}%, à média geométrica bruta, pontilhada. O índice chega ao mínimo "
        "de {minimum} em {minimum_quarter} e termina em {last} em {last_quarter}, contra "
        "{raw} da média bruta. As faixas coloridas decompõem a diferença entre a média "
        "bruta e o índice. Maior contribuição no último trimestre, {group}: "
        "{value} em log × {scale}."
    ),
    "alt.robustness": (
        "Gráfico de linhas de {span}, com {base_quarter} igual a {base_index}. No "
        "último trimestre ({last_quarter}): {series}. A faixa sombreada é o intervalo de "
        "{ci}% do índice publicado, e a última série é tracejada."
    ),
    "alt.robustness.series": "{label}, {value}",
    "alt.patterns": (
        "Três painéis com trajetórias de apartamentos por bairro, com medianas por biênio "
        "de {first_period} a {last_period} e cada bairro centrado na própria média de "
        "{start_year}–{end_year}, igual a {base_index}. {panels} Bairros firmes aparecem "
        "em linhas finas, e os de fronteira, em tracejado cinza."
    ),
    "alt.patterns.panel": (
        "{label}, {size} bairros: o centro do padrão vai de {first} em {first_period} a "
        "{last} em {last_period}, com mínimo de {low} e máximo de {high}."
    ),
    "alt.tax": (
        "Séries trimestrais de {span} da parcela de transações com valor declarado "
        "abaixo da base de cálculo do ITBI, para apartamentos e casas, com linhas "
        "verticais para {milestones}. {series}."
    ),
    "alt.tax.series": "{label}: entre {low} e {high}, com {last} em {quarter}",
    "alt.round_values": (
        "Histograma de {total} valores declarados nominais entre {min_value} e "
        "{max_value} em {period}, em faixas de {bin_width}. As barras escuras, centradas "
        "em múltiplos de {multiple}, reúnem {share} dos registros da janela e têm, em "
        "média, {ratio} vezes o número de transações das demais faixas."
    ),
    "alt.building_age": (
        "Gráfico de barras horizontais das diferenças de valor real por m² de apartamentos "
        "({period}) frente a imóveis com {reference}, observadas e ajustadas por bairro, "
        "área e trimestre: {series}."
    ),
    "alt.building_age.row_adjusted": "{label}, observada {observed} e ajustada {adjusted}",
    "alt.building_age.row_observed": "{label}, observada {observed}",
    "alt.distance": (
        "Gráfico de linhas da mediana do valor declarado real por m² de apartamentos em "
        "faixas de {width} km de distância em linha reta da Praça Sete, até {max_km} km, "
        "para {periods}. Pico da mediana: {peaks}."
    ),
    "alt.distance.peak": "{period}, {value} na faixa de {low} a {high} km",
}
