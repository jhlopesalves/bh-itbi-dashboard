"""English string table for figures, labels and manifest metadata."""

EN_STRINGS: dict[str, str] = {
    # Manifest and section/figure navigation labels
    "manifest.name": "Painel do Mercado Residencial de Belo Horizonte",
    "section.overview": "Overview",
    "section.models": "Models",
    "section.diagnostics": "Diagnostics",
    "figure.map.label": "Map",
    "figure.distribution.label": "Distribution",
    "figure.monthly_trend.label": "Monthly trend",
    "figure.neighbourhoods.label": "Neighbourhoods",
    "figure.trajectories.label": "Trajectories",
    "figure.hedonic_index.label": "Hedonic index",
    "figure.robustness.label": "Robustness",
    "figure.trajectory_patterns.label": "Trajectory patterns",
    "figure.tax_base.label": "Tax base",
    "figure.round_values.label": "Round values",
    "figure.building_age.label": "Building age",
    "figure.distance.label": "Distance",
    # Shared figure terms
    "shared.type.apartment": "Apartments",
    "shared.type.house": "Houses",
    "shared.all_types": "Apartments and houses",
    "shared.city_name": "Belo Horizonte",
    "shared.city_reference": "City-wide reference",
    "shared.unknown_neighbourhood": "Neighbourhood not reported",
    "shared.real_price_axis": "R$/m² (IPCA)",
    "shared.transactions_axis": "Transactions",
    "shared.transactions_hover": "<br>Transactions: %{customdata[1]}",
    "shared.composition.neighbourhood": "Neighbourhood",
    "shared.composition.area": "Area",
    "shared.composition.age_band": "Age band",
    "shared.composition.property_type": "Type",
    "shared.composition.quarter": "Quarter",
    "shared.age.new": "Up to 2 years or off-plan",
    "shared.age.3_10": "3 to 10 years",
    "shared.age.11_25": "11 to 25 years",
    "shared.age.26_plus": "26 years or older",
    "shared.loading": "Loading data…",
    # Overview: map
    "overview.map.title": "Spatial distribution of declared values",
    "overview.map.subtitle": (
        "Colour: real declared value per m² (IPCA), on a fixed scale across the whole period. "
        "Marker area: built area, on a fixed scale. "
        "Clicking a point filters by the neighbourhood reported in the record."
    ),
    "overview.map.static_caption": (
        "Colour: real declared value per m² (IPCA), on a fixed scale across the whole period. "
        "Marker area: built area, on a fixed scale."
    ),
    "overview.map.colorbar_title": "Real<br>R$/m²",
    "overview.map.hover": (
        "<b>%{customdata[1]}</b><br>%{customdata[2]}"
        "<br>Real declared value: R$ %{marker.color:,.0f}/m²"
        "<br>Built area: %{customdata[3]} m²"
        "<br>%{customdata[4]}<extra></extra>"
    ),
    "overview.map.empty": "No records in this selection meet the map criteria.",
    # Overview: distribution
    "overview.distribution.title": "Distribution of declared values",
    "overview.distribution.subtitle": "All valid observations, without tail trimming.",
    "overview.distribution.x_axis": "R$ (log scale)",
    "overview.distribution.metric.price_per_m2_brl_real": "Real declared value (R$/m²)",
    "overview.distribution.metric.price_per_m2_brl": "Nominal declared value (R$/m²)",
    "overview.distribution.metric.value_declared_brl": "Nominal declared value (R$)",
    "overview.distribution.hover": (
        "%{customdata[0]} to %{customdata[1]}<br>Transactions: %{y:,.0f}"
        "<extra>%{fullData.name}</extra>"
    ),
    "overview.distribution.empty": "At least {minimum} valid values are required.",
    # Overview: monthly trend
    "overview.trend.title": "Monthly trend in real values",
    "overview.trend.subtitle": (
        "Median and interquartile range (P25–P75), adjusted for inflation (IPCA). "
        "At least {minimum} transactions per month and type."
    ),
    "overview.trend.reference_name": "BH ({label})",
    "overview.trend.hover": (
        "<b>%{customdata[0]}</b><br>Median: R$ %{y:,.0f}/m²"
        "<br>P25–P75: %{customdata[2]} to %{customdata[3]}"
        "<br>Transactions: %{customdata[1]}<extra>%{fullData.name}</extra>"
    ),
    "overview.trend.reference_hover": (
        "%{customdata[0]}<br>BH: R$ %{y:,.0f}/m²"
        "<br>Transactions: %{customdata[1]}<extra>%{fullData.name}</extra>"
    ),
    "overview.trend.empty": (
        "At least {minimum} transactions per month and type are required.<br>"
        "Broaden the selection."
    ),
    # Overview: neighbourhood comparison
    "overview.comparison.title": "Neighbourhood comparison",
    "overview.comparison.subtitle": (
        "Distribution of price per m² in each neighbourhood. Dark band: P25–P75; "
        "light line: median. The same density scale for every neighbourhood."
    ),
    "overview.comparison.interval_subtitle": (
        "Dot: median. Dark band: P25–P75. Light band: P10–P90."
    ),
    "overview.comparison.x_axis": "R$/m², real values (IPCA {ipca_base}), log scale",
    "overview.comparison.city_median_label": "city median",
    "overview.comparison.median_word": "median",
    "overview.comparison.summary_suffix": "(n < {minimum}: summary)",
    "overview.comparison.aria_label": "Distribution of price per m² by neighbourhood",
    "overview.comparison.tooltip_transactions": "Transactions: {count}",
    "overview.comparison.tooltip_median": "Median",
    "overview.comparison.empty": (
        "At least {minimum} transactions per neighbourhood are required. Broaden the selection."
    ),
    # Overview: quarterly trajectories
    "overview.trajectories.title": "Quarterly trajectories by neighbourhood",
    "overview.trajectories.subtitle": (
        "Quarterly medians of real values, with the city-wide reference. At least "
        "{quarter_minimum} transactions per neighbourhood and quarter; "
        "{city_minimum} for the BH reference."
    ),
    "overview.trajectories.hover": (
        "%{customdata[0]}<br>Median: R$ %{y:,.0f}/m²"
        "<br>Transactions: %{customdata[1]}<extra>%{fullData.name}</extra>"
    ),
    "overview.trajectories.city_hover": (
        "%{customdata[0]}<br>BH: R$ %{y:,.0f}/m²"
        "<br>Transactions: %{customdata[1]}<extra>City-wide reference</extra>"
    ),
    # Models: hedonic index
    "models.hedonic.title": "Adjusted price, raw mean and what separates them",
    "models.hedonic.subtitle": (
        "Apartments and houses, log scale ({base_quarter} = {base_index}). Bands: "
        "contribution of each observed characteristic to the gap between "
        "the raw mean and the index (log × 100)."
    ),
    "models.hedonic.index_label": "Hedonic index",
    "models.hedonic.ci_label": "{percent}% CI",
    "models.hedonic.index_trace": "Hedonic index ({percent}% CI)",
    "models.hedonic.raw_trace": "Raw mean",
    "models.hedonic.hover_header": (
        "<b>%{{customdata[0]}}</b><br>{index_label}: %{{customdata[1]}}"
        "<br>{ci_label}: %{{customdata[2]}} to %{{customdata[3]}}"
        "<br>{raw_label}: %{{customdata[4]}}<br><br>Composition (log × 100)"
    ),
    # Models: robustness
    "models.robustness.title": "The price index under four specifications",
    "models.robustness.caption": (
        "Quarterly index under four specifications ({base_quarter} = {base_index}). "
        "The shaded band is the 95% interval of the published index."
    ),
    "models.robustness.baseline": "Published",
    "models.robustness.price_floor_1000": "Floor R$ 1,000/m²",
    "models.robustness.huber_year": "Huber",
    "models.robustness.ratio_floor_050": "Declared/base ≥ 0.50",
    # Models: trajectory patterns
    "models.patterns.title": "Trajectory patterns by neighbourhood",
    "models.patterns.subtitle": (
        "Apartments, real value per m² adjusted for area and building age, "
        "two-year medians. {neighbourhoods} neighbourhoods with at least "
        "{period_minimum} records in each two-year period "
        "({base_index} = each neighbourhood's own {start_year}–{end_year} mean)."
    ),
    "models.patterns.falling": "Decline and stabilisation",
    "models.patterns.stable": "Stable",
    "models.patterns.rising": "Recent rise",
    "models.patterns.counts": "{size} neighbourhoods ({firm} firm, {borderline} borderline)",
    "models.patterns.member_hover": (
        "<b>%{fullData.name}</b><br>%{x}: %{y:.1f}"
        "<br>In the same pattern in %{customdata:.0%} of resamples<extra></extra>"
    ),
    "models.patterns.centre_hover": (
        "Pattern centre<br>%{x}: %{y:.1f}<br>"
        "8 in 10 resamples: %{customdata[0]:.1f} to %{customdata[1]:.1f}<extra></extra>"
    ),
    # Diagnostics: tax base
    "diagnostics.tax.title": "Declared value against the tax base",
    "diagnostics.tax.subtitle": (
        "Quarterly share of transactions with a declared value below the ITBI tax base. "
        "Positive tax bases only; at least {minimum} transactions per quarter and type."
    ),
    "diagnostics.tax.y_axis": "Share of transactions",
    "diagnostics.tax.milestone.stj": "Tema 1113 (STJ)",
    "diagnostics.tax.milestone.law": "Lei 11.530",
    "diagnostics.tax.milestone.decree": "Decreto 18.735",
    "diagnostics.tax.hover": (
        "%{customdata[0]}<br>Below the base: %{y:.1%}"
        "<br>Transactions: %{customdata[1]}<extra>%{fullData.name}</extra>"
    ),
    "diagnostics.tax.empty": (
        "At least {minimum} transactions with a valid tax base<br>"
        "per quarter and type are required."
    ),
    # Diagnostics: round values
    "diagnostics.heaping.title": "Concentration at round values",
    "diagnostics.heaping.subtitle": (
        "Selection ∩ {start_year}–{end_year}, {min_value} to {max_value}, "
        "bins centred every {bin_width}."
    ),
    "diagnostics.heaping.static_caption": (
        "{start_year}–{end_year}, {min_value} to {max_value}, bins centred every {bin_width}."
    ),
    "diagnostics.heaping.x_axis": "Nominal declared value (R$)",
    "diagnostics.heaping.other_bins": "Other bins",
    "diagnostics.heaping.round_bins": "Near multiples of {multiple}",
    "diagnostics.heaping.hover": (
        "Bin centred at R$ %{x:,.0f}<br>Transactions: %{y:,.0f}<extra></extra>"
    ),
    "diagnostics.heaping.empty": (
        "Insufficient sample in the {start_year}–{end_year} window<br>"
        "and between {min_value} and {max_value}."
    ),
    # Diagnostics: building age
    "diagnostics.age.title": "Real value by building age",
    "diagnostics.age.subtitle_houses": (
        "The selected property type does not include apartments."
    ),
    "diagnostics.age.subtitle_outside": (
        "Apartments, {start_year}–{end_year} window outside the selected period."
    ),
    "diagnostics.age.subtitle_population": "Apartments",
    "diagnostics.age.subtitle_population_filtered": "Apartments in selected neighbourhoods",
    "diagnostics.age.subtitle_base": (
        "{population}, {period}, difference relative to buildings {reference}."
    ),
    "diagnostics.age.subtitle_adjusted": (
        " Teal: difference adjusted for neighbourhood, area and quarter. "
        "Segments: how much composition adds to reach the observed difference."
    ),
    "diagnostics.age.reference_label": "reference",
    "diagnostics.age.observed_label": "observed",
    "diagnostics.age.adjusted_label": "adjusted",
    "diagnostics.age.ci_label": "{percent}% CI",
    "diagnostics.age.legend_aria": "Composition",
    "diagnostics.age.svg_aria": "Real-value differences by building-age band",
    "diagnostics.age.tooltip_transactions": "Transactions: {count}",
    "diagnostics.age.tooltip_mean": "Observed geometric mean: {mean}/m²",
    "diagnostics.age.tooltip_observed": "Observed difference: {value}",
    "diagnostics.age.tooltip_adjusted": "Adjusted difference: {value}",
    "diagnostics.age.tooltip_ci": "{percent}% CI: {lower} to {upper}",
    "diagnostics.age.tooltip_contribution": "Contribution (log × 100)",
    "diagnostics.age.empty": "No eligible apartments in the {start_year}–{end_year} selection.",
    "diagnostics.age.few_neighbourhoods": (
        "Adjustment unavailable: the selection has fewer than {minimum} neighbourhoods."
    ),
    "diagnostics.age.unidentified": (
        "Adjustment unavailable: the selection does not identify all effects."
    ),
    "diagnostics.age.missing_reference": (
        "At least {minimum} transactions in the reference band ({reference}) are required."
    ),
    # Diagnostics: distance
    "diagnostics.distance.title": "Real value by distance from Praça Sete",
    "diagnostics.distance.subtitle": (
        "Apartments, real values, {width} km bands up to {max_km} km. "
        "At least {minimum} apartments per band and period."
    ),
    "diagnostics.distance.x_axis": "Straight-line distance from Praça Sete (km)",
    "diagnostics.distance.hover": (
        "%{customdata[0]}–%{customdata[1]} km<br>Median: R$ %{y:,.0f}/m²"
        "<br>Transactions: %{customdata[2]}<extra>%{fullData.name}</extra>"
    ),
    "diagnostics.distance.empty": (
        "At least {minimum} apartments per {width} km band<br>"
        "and period, with block-face location, are required."
    ),
}
