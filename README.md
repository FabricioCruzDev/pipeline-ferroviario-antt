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
* **Acesso:** [Portal de Dados Abertos da ANTT](https://dados.antt.gov.br/dataset/sistema-de-acompanhamento-do-desempenho-operacional-das-concessionarias-siade)

---

## 📂 Estrutura do Projeto

```bash
pipeline-ferroviario-antt/
├── dags/                  # DAGs do Apache Airflow para orquestração
├── data/
│   ├── bronze/            # Dados brutos extraídos diretamente da fonte
│   ├── silver/            # Dados limpos, tipados e padronizados
│   └── gold/              # Dados modelados prontos para análise e BI
├── src/
│   ├── ingest/            # Scripts da camada de ingestão
│   ├── transform/         # Regras de negócio e limpeza (Silver)
│   └── model/             # Modelagem dimensional (Gold)
├── docs/                  # Dicionário de dados (PDF) e documentação
├── notebooks/             # Análises exploratórias (EDA)
└── README.md
```

---

## 🛠️ Tecnologias Utilizadas
* **Python 3.12**
* **Pandas** (Manipulação e transformação de dados)
* **Requests** (Extração via requisições HTTP)
* **Apache Airflow** (Orquestração do pipeline)

---

## 🚀 Como Executar a Ingestão (Camada Bronze)

1. **Ative o ambiente virtual:**
   ```bash
   source .venv/bin/activate
   ```

2. **Execute o script de ingestão:**
   ```bash
   python src/ingest/ingest_siade.py
   ```

---

## 📌 Roadmap e Melhorias Futuras
- [ ] Limpar ou versionar arquivos antigos da camada Bronze a cada nova execução
- [ ] Implementar camada Silver (limpeza, tratamento de nulos e padronização de colunas)
- [ ] Desenvolver modelagem dimensional na camada Gold (Fatos e Dimensões de origem/destino e mercadorias)
- [ ] Orquestrar o fluxo completo de ponta a ponta com Apache Airflow
- [ ] Implementar testes automatizados e validação de qualidade de dados

---

## 👨‍💻 Autor
**Fabricio Mendes** 
    – Maquinista ferroviário 
    – Cursando MBA em Logística e Supply Chain Management
    – Desenvolvedor e Profissional de Dados.

*Conectando a operação nos trilhos à inteligência de dados na logística.*

