# 🚂 Pipeline de Dados - Transporte Ferroviário (ANTT)

Projeto de Engenharia de Dados focado na extração, tratamento e modelagem de dados públicos do transporte ferroviário brasileiro (ANTT - SIADE).

## 🎯 Objetivo e Motivação

Construir um pipeline de dados completo (arquitetura **Bronze → Silver → Gold**) para analisar a movimentação mensal de cargas nas ferrovias federais concedidas.

**Por que este projeto existe?**

Unindo a vivência prática na operação ferroviária com a Engenharia de Dados, o propósito deste pipeline é entender a fundo como as concessionárias utilizam a malha ferroviária brasileira. A partir do cruzamento e da análise desses dados operacionais, busca-se identificar gargalos, oportunidades de otimização e melhorias estratégicas para o setor logístico e de *supply chain*.

---

## 📊 Fonte de Dados

- **Dataset:** Sistema de Acompanhamento do Desempenho Operacional das Concessionárias (SIADE)
- **Órgão:** Agência Nacional de Transportes Terrestres (ANTT / SUFER / GEROF)
- **Cobertura e Granularidade:** Histórico anual com registros mensais (2006 até o ano vigente)
- **Formatos Disponíveis:** CSV, JSON e Dicionário de Dados em PDF
- **Frequência de Atualização:** Mensal
- **Acesso:** [Portal de Dados Abertos da ANTT](https://antt.gov.br)

---

## 📂 Estrutura do Projeto

```bash
pipeline-ferroviario-antt/
├── dags/                              # DAGs do Apache Airflow para orquestração
├── dashboards/                        # Dashboards e visualizações
├── data/
│   ├── bronze/
│   │   └── siade/                     # Dados brutos (CSV) extraídos da fonte
│   ├── silver/
│   │   └── siade/                     # Dados limpos e tipados (Parquet)
│   └── gold/                          # Tabelas analíticas e KPIs prontos para BI
│       ├── fluxos_od/                 # Principais pares Origem-Destino
│       ├── participacao_uf/           # Movimentação por UF de origem e destino
│       ├── producao_ferrovia/         # TU/TKU por ferrovia e mês
│       ├── producao_mercadoria/       # Ranking de grupos de carga
│       └── resumo_mensal/             # Visão consolidada mensal
├── docs/
│   ├── fontes.md
│   └── producao_origem_destino_dicionario_dados.pdf
├── notebooks/                         # Análises exploratórias (EDA)
├── src/
│   ├── ingest/
│   │   └── ingest_siade.py            # Ingestão e retenção (camada Bronze)
│   ├── transform/
│   │   ├── clean_bronze.py
│   │   ├── transform_siade_silver.py  # Transformação e padronização (Silver)
│   │   └── transform_siade_gold.py    # Modelagem analítica (Gold)
│   ├── model/                         # Modelos e lógica de domínio
│   ├── utils/
│   │   └── paths.py                   # Gerenciamento de caminhos
│   └── run_pipeline.py                # Orquestrador local ponta a ponta
├── tests/
│   └── silver_qa.py                   # Validação de qualidade da camada Silver
├── requirements.txt
└── README.md
```

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.12**
- **Pandas** — Manipulação, agregação e transformação de dados
- **PyArrow / FastParquet** — Armazenamento colunar Parquet com compressão Snappy
- **Requests** — Extração via requisições HTTP
- **Apache Airflow** — Orquestração em produção

---

## 🔄 Arquitetura e Etapas do Pipeline

### 1. Camada Bronze (Ingestão e Retenção)

Responsável por armazenar os dados brutos exatamente como foram extraídos da fonte oficial.

**Limpeza / Retenção:** Embora a camada Bronze preserve a imutabilidade dos arquivos extraídos, foi implementada uma política de retenção que mantém apenas os N arquivos mais recentes, evitando o acúmulo desnecessário de histórico no armazenamento.

### 2. Camada Silver (Transformação e Padronização)

Etapa principal de refinamento e tipagem dos dados brutos. O pipeline executa as seguintes regras:

- **Leitura Segura:** Carregamento inicial de todos os campos como `string` para evitar falhas de parsing e perda de informação.
- **Padronização de Colunas:** Conversão automática de todos os cabeçalhos para o padrão `snake_case`.
- **Conversão Temporal:** Tratamento da coluna `Mes_Ano` para o formato de data padronizado (`data_referencia`).
- **Normalização Numérica:** Conversão de valores no formato brasileiro (vírgula decimal) para numérico nas métricas ferroviárias TU (Tonelada Útil) e TKU (Tonelada-Quilômetro Útil).
- **Higienização de Textos:** Remoção de espaços excedentes (`strip`) e padronização em caixa alta (`upper`).
- **Auditoria e Linhagem:** Inclusão das colunas de rastreabilidade `data_ingestao` e `arquivo_origem`.
- **Armazenamento Otimizado:** Gravação dos dados refinados no formato Parquet com compressão Snappy.

### 3. Qualidade de Dados (`silver_qa`)

Módulo dedicado à governança e confiabilidade da camada Silver. Executa um checklist automatizado de qualidade após a transformação para validar tipagem, consistência e integridade dos dados antes de seguirem para a modelagem analítica.

### 4. Camada Gold (Modelagem Analítica e KPIs)

Camada de consumo estruturada com base no Anuário do Setor Ferroviário da ANTT, gerando tabelas agregadas em Parquet prontas para ferramentas de BI e consultas analíticas:

| Tabela / KPI           | Descrição                                              | Granularidade   |
|------------------------|--------------------------------------------------------|-----------------|
| `producao_ferrovia`    | Produção total (TU e TKU) e share de mercado por concessionária | Mensal / Anual |
| `producao_mercadoria`  | Ranking de movimentação por grupos de carga            | Mensal / Anual  |
| `fluxos_od`            | Principais pares de Origem-Destino (O/D) em TU e TKU    | Mensal          |
| `participacao_uf`      | Participação e fluxo de carga por estado (UF) de origem e destino | Mensal / Anual |
| `resumo_mensal`        | Série histórica consolidada de TU e TKU da malha concedida | Mensal       |

**Glossário:**  
- **TU** = Tonelada Útil  
- **TKU** = Tonelada-Quilômetro Útil (mede o volume transportado multiplicado pela distância percorrida)

---

## 🚀 Como Executar o Pipeline

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Execute o pipeline completo (Bronze → Silver → QA → Gold):

```bash
python src/run_pipeline.py
```

**(Opcional)** Execução modular por etapa:

```bash
# 1. Ingestão (Camada Bronze)
python src/ingest/ingest_siade.py

# 2. Transformação (Camada Silver)
python src/transform/transform_siade_silver.py

# 3. Validação de Qualidade (Silver QA)
python tests/silver_qa.py

# 4. Agregação Analítica (Camada Gold)
python src/transform/transform_siade_gold.py
```

---

## 📌 Roadmap e Melhorias Futuras

### Concluído

- [x] Implementar política de retenção na camada Bronze (mantendo os N arquivos mais recentes)
- [x] Implementar camada Silver (leitura segura, tipagem de TU/TKU, datas e padronização `snake_case` em Parquet/Snappy) — `transform_siade_silver.py`
- [x] Implementar validação de qualidade de dados na Silver (`tests/silver_qa.py`)
- [x] Desenvolver camada Gold com os principais KPIs ferroviários (`transform_siade_gold.py`)
- [x] Unificar execução ponta a ponta via `src/run_pipeline.py`

### Próximos Passos

- [ ] **Qualidade na Gold (`gold_qa`):** Validar integridade das agregações, totais de TU/TKU e consistência entre camadas
- [ ] **Evolução da Modelagem Gold:**
  - Implementar tabelas de dimensões dedicadas (`dim_ferrovia`, `dim_mercadoria`, `dim_estacao`)
  - Adicionar particionamento por ano/mês conforme o crescimento do histórico
  - Calcular indicadores avançados: Índice de Concentração (HHI) por corredor e comparativo ano contra ano (YoY)
- [ ] **Integração de Dados:** Cruzar movimentação de cargas com datasets de acidentes ferroviários ou material rodante da ANTT
- [ ] **Camada de Consumo & BI:** Exportar tabelas Gold para DuckDB / SQLite para consultas SQL interativas e conectar a dashboards (Power BI, Metabase ou Streamlit)
- [ ] **Orquestração:** Migrar a execução do `run_pipeline.py` para DAGs agendadas no Apache Airflow

---

## 👨‍💻 Autor

**Fabricio Mendes**  
– Maquinista ferroviário  
– Cursando MBA em Logística e Supply Chain Management  
– Desenvolvedor e Profissional de Dados  

*Conectando a operação nos trilhos à inteligência de dados na logística.*
