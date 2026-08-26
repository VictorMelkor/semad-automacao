# 🌱 Automação de Processos Ambientais — SEMAD

> Sistema de automação para extração estruturada de informações de documentos de fiscalização ambiental, utilizando processamento de PDFs, modelos de linguagem (LLMs) e geração automatizada de relatórios HTML.

---

## 🚀 Tecnologias

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=fff)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-4285F4?style=for-the-badge&logo=google&logoColor=fff)
![OpenRouter](https://img.shields.io/badge/OpenRouter-000?style=for-the-badge)
![Jinja2](https://img.shields.io/badge/Jinja2-B41717?style=for-the-badge&logo=jinja&logoColor=fff)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=fff)

Principais bibliotecas utilizadas:

- **Python** — linguagem principal da aplicação.
- **pdfplumber** — extração de texto dos documentos PDF.
- **Google Gemini** — modelo principal utilizado para extração estruturada.
- **OpenRouter** — provedor alternativo utilizado como fallback.
- **Pydantic** — definição de modelos de dados.
- **Jinja2** — geração do relatório HTML a partir de template.
- **python-dotenv** — carregamento das credenciais por variáveis de ambiente.
- **Requests** — comunicação HTTP com o OpenRouter.
- **BeautifulSoup4** — processamento de dados auxiliares em HTML.

---

## 📌 Visão geral

O sistema foi desenvolvido para auxiliar o processamento de documentos relacionados a **ações de fiscalização ambiental**, automatizando a extração de informações que precisam ser posteriormente utilizadas no registro dos processos.

A aplicação recebe documentos PDF de fiscalização, extrai seu conteúdo textual, utiliza modelos de linguagem para identificar e estruturar as informações relevantes e, posteriormente, gera um documento HTML padronizado com os dados extraídos.

O objetivo é **reduzir o trabalho manual de transcrição e organização das informações**, mantendo a conferência humana como etapa necessária antes do registro definitivo no sistema oficial.

O sistema atualmente é executado por linha de comando:

```bash
python app.py   
```
---
## 🧠 Funções principais

### 📄 Extração de informações do PDF
• Recebe documentos PDF como entrada.

• Utiliza pdfplumber para extrair o conteúdo textual.

• Realiza uma limpeza básica do texto extraído.

• Ignora páginas nas quais não seja possível obter texto.

---

### 🤖 Extração estruturada com LLM

A aplicação utiliza modelos de linguagem para transformar o texto do processo em informações estruturadas.

Entre os dados extraídos estão:

• código do alerta;

• plataforma responsável pelo alerta;

• número da ação de fiscalização;

• órgão fiscalizador;

• data da ação;

• Cadastro Ambiental Rural (CAR);

• áreas de supressão;

• fitofisionomia;

• unidade de conservação;

• descrição da atividade fiscalizatória;

• autos de infração;

• identificação do autuado;

• município da infração.

As regras de extração são definidas em um prompt específico, incluindo regras de negócio para priorização e interpretação dos campos.

---

### 🔄 Fallback entre modelos e provedores

O processamento utiliza uma estratégia de fallback para aumentar a disponibilidade da etapa de inteligência artificial.

A ordem atual é:

1. Gemini 2.5 Flash;
2. Gemini 2.0 Flash;
3. OpenRouter.

Caso um modelo Gemini apresente falha, o sistema tenta o próximo modelo configurado. Se todos os modelos Gemini falharem, o OpenRouter é utilizado como alternativa.

---
### 🔎 Parser e validação

Após a resposta da LLM:

• o conteúdo é convertido para uma estrutura Python;

• o JSON é localizado e interpretado;

• campos textuais são normalizados;

• valores numéricos são convertidos para float;

• valores ausentes são representados por NA;

• a estrutura dos autos de infração é normalizada;

• são realizadas verificações básicas de consistência.

---
### 🌐 Geração de relatório HTML

Os dados validados são enviados para um template Jinja2.

O sistema gera um relatório HTML padronizado contendo os dados extraídos e os autos de infração encontrados no documento.

Os valores numéricos são apresentados no formato decimal utilizado no Brasil.

---
### 👁️ Revisão humana

O HTML gerado não é considerado o registro definitivo dos dados.

Antes do registro no sistema oficial, o documento gerado é conferido manualmente com o PDF original.

Essa etapa permite identificar eventuais erros de extração, interpretação ou estruturação produzidos durante o processamento automatizado.

---

## 🔄 Fluxo de processamento
```
PDF
 ↓
Extração de texto
 ↓
Construção do prompt
 ↓
Gemini
 ├── Gemini 2.5 Flash
 └── Gemini 2.0 Flash
       ↓ em caso de falha
    OpenRouter
 ↓
Parser JSON
 ↓
Validação e normalização
 ↓
Renderização Jinja2
 ↓
Relatório HTML
 ↓
Revisão humana
 ↓
Registro no sistema oficial
```
---
## 🔧 Configuração

### 1. Requisitos

- Python 3.x
- Chave de API do Google Gemini
- Chave de API do OpenRouter

As dependências Python estão especificadas no arquivo `requirements.txt`.

### 2. Instalação

Clone o repositório:

```bash
git clone <URL_DO_REPOSITORIO>
```

Entre no diretório:
```bash
cd <NOME_DO_PROJETO>
```
Crie um ambiente virtual:
```bash
python -m venv .venv
```
Ative o ambiente virtual.

```bash
.venv\Scripts\activate
```
Instale as dependências:
```bash
pip install -r requirements.txt
```

### 3. Variáveis de ambiente

Crie um arquivo .env na raiz do projeto:

```bash
GEMINI_API_KEY=sua_chave_gemini
OPENROUTER_API_KEY=sua_chave_openrouter
```
As chaves são carregadas automaticamente pelo config.py.

--- 
## ▶️ Como executar
### 1. Processar os PDFs da pasta padrão

Coloque os documentos na pasta:
```bash
entrada/
``` 
Execute:
```bash
python app.py
```
Os PDFs encontrados na pasta entrada/ serão processados em lote.

Os relatórios HTML serão gravados em:
```bash
saida/
```
### 2. Processar uma pasta específica

Também é possível informar uma pasta:
```bash
python app.py caminho/da/pasta
```
Nesse caso, todos os arquivos .pdf encontrados no diretório informado serão processados.

### 3. Processar arquivos específicos

Também é possível informar diretamente um ou mais PDFs:
```bash
python app.py arquivo1.pdf arquivo2.pdf
```

--- 
## 📤 Saída

Para cada PDF processado com sucesso, o sistema gera um arquivo HTML correspondente na pasta saida/.

Por exemplo:
```bash
entrada/
└── processo_123.pdf

        ↓

saida/
└── processo_123.html
```
O nome do HTML é baseado no nome do arquivo PDF de origem.

---
## ⚠️ Limitações

A utilização de modelos de linguagem introduz limitações inerentes à tecnologia.

O sistema realiza validações estruturais e de formato, mas essas validações não garantem a exatidão jurídica ou factual das informações extraídas.

Entre as possíveis limitações estão:

•interpretação incorreta de informações presentes no documento;

• omissão de informações;

• identificação incorreta de campos;

• dificuldades com documentos cuja estrutura textual não seja 
adequadamente extraída do PDF;

• respostas inesperadas dos modelos de linguagem;

• indisponibilidade ou limite de utilização dos provedores de IA.

Por esse motivo, o HTML gerado não substitui a conferência do documento original.

---
## 👤 Revisão humana

A revisão humana é parte integrante do fluxo atual do sistema.

Após a geração do HTML, os dados são conferidos manualmente com o PDF original durante o processo de registro no sistema oficial.

A automação tem como objetivo auxiliar a transcrição e organização das informações, e não eliminar a responsabilidade da conferência dos dados antes do registro definitivo.

---
## 🔮 Evoluções planejadas

O projeto possui funcionalidades e extensões previstas que ainda não fazem parte da versão operacional atual.

Entre elas:

• geração automatizada de documentos de ofício;
• preenchimento automático de informações institucionais;
• identificação da Promotoria de Justiça responsável;
• preenchimento do nome do Promotor de Justiça;
• utilização automatizada da base de Promotorias de Justiça;
• aprimoramento do sistema de logs;
• evolução dos mecanismos de validação.

Essas funcionalidades foram mantidas como possibilidades de evolução e não devem ser consideradas funcionalidades disponíveis na versão atual.

---
## 🧪 Componentes experimentais

Durante o desenvolvimento foram criados scripts auxiliares para testes e experimentação de etapas específicas do processamento.

Entre eles:

- `main.py` — teste de extração, limpeza e pré-processamento;
- `test_pipeline.py` — execução manual das etapas do pipeline para diagnóstico;
- `text_cleaner.py` — experimentação com normalização de texto;
- `text_preprocessor.py` — estruturação experimental do texto;
- `dgb_models.py` — consulta aos modelos disponíveis no Gemini;
- `promotorias_builder.py` — construção da base auxiliar de Promotorias de Justiça.

Esses componentes não fazem parte do fluxo operacional atualmente utilizado.

---

## 📚 Aprendizados aplicados

O projeto envolve a aplicação prática de conceitos de:

- Desenvolvimento em Python;
- processamento e extração de texto de documentos PDF;
- integração com APIs de inteligência artificial;
- engenharia de prompts;
- extração estruturada com modelos de linguagem;
- tratamento e validação de dados;
- utilização de Pydantic;
- arquitetura baseada em pipeline;
- estratégia de fallback entre provedores;
- geração de documentos com templates Jinja2;
- variáveis de ambiente e gerenciamento de credenciais;
- processamento em lote;
- automação de tarefas administrativas;
- integração entre componentes determinísticos e modelos de IA;
- revisão humana de resultados produzidos por IA.

---

## 👨‍💻 Sobre o autor

**Victor Rodrigues**

Desenvolvedor Full Stack em formação, com interesse em desenvolvimento de software, automação de processos e aplicação prática de inteligência artificial para resolução de problemas reais.

[![GitHub - victormelkor](https://img.shields.io/badge/GitHub-victormelkor-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/VictorMelkor)

---

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo `LICENSE` para mais detalhes.