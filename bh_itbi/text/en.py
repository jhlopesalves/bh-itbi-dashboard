"""English string table for figures, labels and manifest metadata."""

from bh_itbi.config import COMPARISON_PROBABILITIES, QUARTILE_PROBABILITIES

_IQR = f"P{round(100 * QUARTILE_PROBABILITIES[0])}–P{round(100 * QUARTILE_PROBABILITIES[-1])}"
_OUTER = (
    f"P{round(100 * COMPARISON_PROBABILITIES[0])}–P{round(100 * COMPARISON_PROBABILITIES[-1])}"
)

EN_STRINGS: dict[str, str] = {
    # Manifest and section/figure navigation labels
    "manifest.name": "Painel do Mercado Residencial de Belo Horizonte",
    "source.itbi": (
        "The data come from the official ITBI records of the Prefeitura de Belo Horizonte "
        "(CC BY 4.0), processed and made available in the {dataset} dataset on Hugging Face."
    ),
    "source.basemap": (
        "The basemap uses layers from the Prefeitura de Belo Horizonte and Prodabel, "
        "published on BHMap (CC BY 4.0)."
    ),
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
    "shared.age.new": "Up to {high} years or off-plan",
    "shared.age.3_10": "{low} to {high} years",
    "shared.age.11_25": "{low} to {high} years",
    "shared.age.26_plus": "{low} years or older",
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
        "Median and interquartile range (" + _IQR + "), adjusted for inflation (IPCA). "
        "At least {minimum} transactions per month and type."
    ),
    "overview.trend.reference_name": "BH ({label})",
    "overview.trend.hover": (
        "<b>%{customdata[0]}</b><br>Median: R$ %{y:,.0f}/m²"
        "<br>" + _IQR + ": %{customdata[2]} to %{customdata[3]}"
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
        "Distribution of price per m² in each neighbourhood. Dark band: " + _IQR + "; "
        "light line: median. The same density scale for every neighbourhood."
    ),
    "overview.comparison.interval_subtitle": (
        "Dot: median. Dark band: " + _IQR + ". Light band: " + _OUTER + "."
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
        "the raw mean and the index (log × {scale})."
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
        "The shaded band is the {ci} interval of the published index."
    ),
    "models.robustness.baseline": "Published",
    "models.robustness.price_floor_1000": "Floor {price}/m²",
    "models.robustness.huber_year": "Huber",
    "models.robustness.ratio_floor_050": "Declared/base ≥ {ratio}",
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
    # Manifest alt texts (every number is filled in by the export from the data)
    "alt.map": (
        "Map of Belo Horizonte, drawn over neighbourhood outlines, with {shown} block-face "
        "centroids sized by built area and coloured by real declared value per m² on the "
        "Viridis scale, from {lower} or less to {upper} or more."
    ),
    "alt.distribution": (
        "Overlaid histogram, on a logarithmic scale, of real declared value per m² from "
        "{span}: {series}. Dotted vertical lines mark the medians. Every valid "
        "observation is kept, without tail trimming."
    ),
    "alt.distribution.series": "{label} ({count} records, median {median})",
    "alt.trend": (
        "Monthly series from {span} of the median and interquartile range (" + _IQR + ") of "
        "real declared value per m². {series}."
    ),
    "alt.trend.series": "{label}: median between {low} and {high}, with {last} in {month}",
    "alt.neighbourhoods": (
        "Density curves, on a logarithmic scale, of real declared value per m² ({period}) "
        "for {count} reference neighbourhoods, ordered by median and compared with the "
        "city median of {city}: {series}. Each curve marks its " + _IQR + " band and median."
    ),
    "alt.neighbourhoods.series": "{name} ({median})",
    "alt.trajectories": (
        "Quarterly series from {span} of median real declared value per m² in {names}, "
        "against the dashed Belo Horizonte reference line. Range of the quarterly "
        "medians: {series}."
    ),
    "alt.trajectories.series": "{name}, from {low} to {high}",
    "alt.hedonic": (
        "Line chart, on a logarithmic scale, from {span} ({base_quarter} = "
        "{base_index}), comparing the hedonic price index for apartments and houses, with "
        "its {ci}% interval, against the dotted raw geometric mean. The index reaches a "
        "minimum of {minimum} in {minimum_quarter} and ends at {last} in {last_quarter}, "
        "against {raw} for the raw mean. The coloured bands break down the gap between the "
        "raw mean and the index. Largest contribution in the last quarter, {group}: "
        "{value} in log × {scale}."
    ),
    "alt.robustness": (
        "Line chart from {span}, with {base_quarter} at {base_index}. In the last "
        "quarter ({last_quarter}): {series}. The shaded band is the {ci}% interval of the "
        "published index, and the last series is dashed."
    ),
    "alt.robustness.series": "{label}, {value}",
    "alt.patterns": (
        "Three panels of apartment trajectories by neighbourhood, with two-year medians "
        "from {first_period} to {last_period} and each neighbourhood centred on its own "
        "{start_year}–{end_year} mean of {base_index}. {panels} Firm neighbourhoods are "
        "thin lines; borderline ones are dashed grey."
    ),
    "alt.patterns.panel": (
        "{label}, {size} neighbourhoods: the pattern centre goes from {first} in "
        "{first_period} to {last} in {last_period}, with a minimum of {low} and a maximum "
        "of {high}."
    ),
    "alt.tax": (
        "Quarterly series from {span} of the share of transactions declared below the "
        "ITBI tax base, for apartments and houses, with vertical lines for {milestones}. "
        "{series}."
    ),
    "alt.tax.series": "{label}: between {low} and {high}, with {last} in {quarter}",
    "alt.round_values": (
        "Histogram of {total} nominal declared values between {min_value} and "
        "{max_value} in {period}, in bins of {bin_width}. The dark bars, centred on "
        "multiples of {multiple}, account for {share} of the records in the window and "
        "average {ratio} times the number of transactions of the other bins."
    ),
    "alt.building_age": (
        "Horizontal bar chart of real-value differences per m² for apartments ({period}) "
        "relative to buildings {reference}, observed and adjusted for neighbourhood, area "
        "and quarter: {series}."
    ),
    "alt.building_age.row_adjusted": "{label}, observed {observed} and adjusted {adjusted}",
    "alt.building_age.row_observed": "{label}, observed {observed}",
    "alt.distance": (
        "Line chart of median real declared value per m² for apartments across {width} km "
        "bands of straight-line distance from Praça Sete, up to {max_km} km, for "
        "{periods}. Peak of the median: {peaks}."
    ),
    "alt.distance.peak": "{period}, {value} in the {low} to {high} km band",
}
