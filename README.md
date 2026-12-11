# 🚂 Pipeline de Dados - Transporte Ferroviário (ANTT)

Projeto de Engenharia de Dados focado na extração, tratamento e modelagem de dados públicos do transporte ferroviário brasileiro (ANTT - SIADE).

## 🎯 Objetivo e Motivação
Construir um pipeline de dados completo (arquitetura **Bronze → Silver → Gold**) para analisar a movimentação mensal de cargas nas ferrovias federais concedidas. 

**Por que este projeto existe?**  
Unindo a vivência prática na operação ferroviária com a Engenharia de Dados, o propósito deste pipeline é entender a fundo como as concessionárias utilizam a malha ferroviária brasileira. A partir do cruzamento e da análise desses dados operacionais, busca-se identificar gargalos, oportunidades de otimização e melhorias estratégicas para o setor logístico e de *supply chain*.

---

## 📊 Fonte de Dados
* **Dataset:** Sistema de Acompanhamento do Desempenho Operacional das Concessionárias (SIADE)
* **Órgão:** Agência Nacional de Transportes Terrestres (ANTT / SUFER / GEROF)
* **Cobertura e Granularidade:** Histórico anual com registros mensais (2006 até o ano vigente)
* **Formatos Disponíveis:** CSV, JSON e Dicionário de Dados em PDF
* **Frequência de Atualização:** Mensal
* **Acesso:** [Portal de Dados Abertos da ANTT](https://antt.gov.br)

---

## 📂 Estrutura do Projeto

```bash
pipeline-ferroviario-antt/
├── dags/                  # DAGs do Apache Airflow para orquestração
├── data/
│   ├── bronze/            # Dados brutos extraídos diretamente da fonte
│   ├── silver/            # Dados limpos, tipados e padronizados (Parquet)
│   └── gold/              # Dados modelados prontos para análise e BI
├── src/
│   ├── ingest/            # Scripts da camada de ingestão e retenção
│   ├── transform/         # Regras de limpeza, padronização e QA (Silver)
│   └── model/             # Modelagem dimensional (Gold)
├── docs/                  # Dicionário de dados (PDF) e documentação
├── notebooks/             # Análises exploratórias (EDA)
└── README.md
```

---

## 🛠️ Tecnologias Utilizadas
* **Python 3.12**
* **Pandas** (Manipulação e transformação de dados)
* **PyArrow / FastParquet** (Armazenamento colunar Parquet com compressão Snappy)
* **Requests** (Extração via requisições HTTP)
* **Apache Airflow** (Orquestração do pipeline)

---

## 🔄 Arquitetura e Etapas do Pipeline

### 1. Camada Bronze (Ingestão e Retenção)
Responsável por armazenar os dados brutos exatamente como foram extraídos da fonte oficial.
* **Limpeza / Retenção:** Embora a camada Bronze preserve a imutabilidade dos arquivos extraídos, foi implementada uma política de retenção que **mantém apenas os N arquivos mais recentes**, evitando o acúmulo desnecessário de histórico no armazenamento.

### 2. Camada Silver (Transformação e Padronização)
Etapa principal de refinamento e tipagem dos dados brutos. O pipeline executa as seguintes regras:
* **Leitura Segura:** Carregamento inicial de todos os campos como `string` para evitar falhas de parsing e perda de informação.
* **Padronização de Colunas:** Conversão automática de todos os cabeçalhos para o padrão `snake_case`.
* **Conversão Temporal:** Tratamento da coluna `Mes_Ano` para o formato de data padronizado (`data_referencia`).
* **Normalização Numérica:** Conversão de valores no formato brasileiro (vírgula decimal) para numérico nas métricas ferroviárias **TU** (Tonelada Útil) e **TKU** (Tonelada Quilômetro Útil).
* **Higienização de Textos:** Remoção de espaços excedentes (`strip`) e padronização em caixa alta (`upper`).
* **Auditoria e Linhagem:** Inclusão das colunas de rastreabilidade `data_ingestao` e `arquivo_origem`.
* **Armazenamento Otimizado:** Gravação dos dados refinados no formato **Parquet** com compressão **Snappy**.

### 3. Qualidade de Dados (`silver_qa`)
Módulo dedicado à governança e confiabilidade da camada Silver. Executa um **checklist automatizado de qualidade** após a transformação para validar tipagem, consistência e integridade dos dados antes de seguirem para a modelagem analítica.

---

## 🚀 Como Executar o Pipeline

1. **Ative o ambiente virtual:**
   ```bash
   source .venv/bin/activate
   ```

2. **Execute a ingestão (Camada Bronze):**
   ```bash
   python src/ingest/ingest_siade.py
   ```

3. **Execute a transformação e validação (Camada Silver):**
   ```bash
   python src/transform/transform_siade.py
   python src/transform/silver_qa.py
   ```

---

## 📌 Roadmap e Melhorias Futuras
- [x] Limpar ou versionar arquivos antigos da camada Bronze a cada nova execução (Política de retenção dos N mais recentes)
- [x] Implementar camada Silver (leitura segura, tipagem de TU/TKU, datas e padronização `snake_case` em Parquet/Snappy)
- [x] Implementar validação de qualidade de dados na Silver (`silver_qa`)
- [ ] Desenvolver modelagem dimensional na camada Gold (Fatos e Dimensões de origem/destino e mercadorias)
- [ ] Orquestrar o fluxo completo de ponta a ponta com Apache Airflow

---

## 👨‍💻 Autor
**Fabricio Mendes** 
    – Maquinista ferroviário 
    – Cursando MBA em Logística e Supply Chain Management
    – Desenvolvedor e Profissional de Dados.

*Conectando a operação nos trilhos à inteligência de dados na logística.*
