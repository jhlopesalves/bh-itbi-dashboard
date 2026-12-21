# Painel do Mercado Residencial de Belo Horizonte

![Python](https://img.shields.io/badge/Python-22313a?style=flat&logo=python&logoColor=f7f4ee)
![Dash](https://img.shields.io/badge/Dash-1d6f73?style=flat&logo=dash&logoColor=f7f4ee)
![Plotly](https://img.shields.io/badge/Plotly-22313a?style=flat&logo=plotly&logoColor=f7f4ee)

Mapas, distribuições e índices para explorar o mercado residencial de Belo Horizonte entre 2016 e 2025, a partir dos registros de ITBI da Prefeitura de Belo Horizonte. Filtros interativos permitem definir recortes no panorama e nos diagnósticos e compartilhar a seleção por link.

**[Acessar o painel interativo](https://bh-itbi-dashboard.onrender.com/)**

![Panorama com filtros, indicadores, mapa do valor real por m², histograma, séries mensais, distribuições por bairro e séries trimestrais por bairro.](docs/images/panorama.png)

*Panorama dos valores declarados de apartamentos e casas no recorte padrão, com mapa, distribuições, séries mensais e séries trimestrais por bairro.*

![Índice hedônico em verde-petróleo com intervalo de confiança de 95%, média geométrica bruta pontilhada e faixas de composição por bairro, área, idade e tipo.](docs/images/indice-hedonico.png)

*Índice hedônico, média geométrica bruta e decomposição da diferença por característica observada na amostra de apartamentos e casas (1º tri. 2016 = 100).*

A aba de índices também apresenta três padrões de trajetória para apartamentos. As medianas por biênio usam valores reais por m² ajustados por área e faixa de idade, centrados na média de cada bairro. A frequência de permanência no mesmo padrão nas reamostragens distingue bairros firmes e de fronteira.

![Três painéis de padrões de trajetória por bairro: queda e estabilização, estáveis e alta recente, com o centro de cada padrão em linha forte, bairros firmes em linhas finas e bairros de fronteira em tracejado cinza.](docs/images/padroes-trajetoria.png)

*Padrões de trajetória de apartamentos por biênio (100 = média do próprio bairro em 2016–2025), com firmeza avaliada por reamostragem de faces de quadra.*

## Executar localmente

Com o [uv](https://docs.astral.sh/uv/) instalado, na pasta do projeto:

```bash
uv sync --frozen
uv run python main.py prepare
uv run python main.py
```

Acesse [http://127.0.0.1:8050/](http://127.0.0.1:8050/) no navegador.

## Exportar figuras para o site

Depois de alterar uma figura, execute `uv run python -m bh_itbi.export` com os dados e modelos preparados, as dependências de desenvolvimento e o Chrome ou Chromium instalado. O comando usa o recorte padrão e a comparação de índices de `docs/robustness/index_trajectories.csv`. Para conferir o resultado em outra pasta, acrescente `--output pasta`.

A pasta [`web/`](web/) contém as figuras em português e inglês e o [manifesto](web/figures.json) com a ordem, os títulos, as legendas, os textos alternativos, as fontes (`source`) e as dimensões em pixels. A exportação converte os SVGs em WebP sem perdas, com resolução dupla e [Liberation Sans](fonts/OFL.txt), para preservar a tipografia no site.

O mapa usa dados da Prefeitura de Belo Horizonte e da Prodabel, publicados no [BHMap](https://dados.pbh.gov.br/dataset/portal-bhmap) sob a licença Creative Commons Atribuição. Os [limites simplificados](data/bh_neighbourhoods.json) vêm da camada [Bairro Popular](https://dados.pbh.gov.br/dataset/bairro-popular). O [segundo arquivo](data/bh_landmarks.json) reúne as vias principais (`LOGRADOURO_DESTAQUE`), o contorno da Lagoa da Pampulha (`LAGOA_PAMPULHA`, `ID_RPSA` 18) e os nomes e pontos de referência de bairros selecionados (`BAIRRO_POPULAR`). As coordenadas estão em EPSG:4326. A exportação projeta as camadas em Web Mercator sem consultar serviços de mapas.

## Auditoria de robustez

A pasta [`docs/robustness`](docs/robustness/report.md) reúne uma auditoria reprodutível dos resultados analíticos (relatório em inglês): a reprodução do índice hedônico publicado, um protocolo de sensibilidade fixado antes da execução, estimadores robustos com inferência agrupada por bairro, a estabilidade dos padrões de trajetória e diagnósticos descritivos. A auditoria mostra quanto as estimativas dependem das escolhas de população e de estimador.

```bash
uv run python main.py prepare
uv run python main.py audit --output docs/robustness
```

## Dados

Os dados são provenientes dos registros oficiais de ITBI da Prefeitura de Belo Horizonte (CC BY 4.0), tratados e disponibilizados no conjunto de dados [pracadata/brazil-itbi](https://huggingface.co/datasets/pracadata/brazil-itbi), no Hugging Face.

O código do projeto é disponibilizado sob a licença MIT.
