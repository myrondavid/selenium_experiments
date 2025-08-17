# Selenium Experiments - Geração Automática de Scripts

Este projeto utiliza IA (Google Gemini) para gerar automaticamente scripts Selenium baseados em arquivos HTML e ações desejadas.

## 📋 Pré-requisitos

- Python 3.11+
- Google Chrome (para execução dos scripts Selenium)
- Chave de API do Google Gemini
- Chave de API da OpenAI (opcional)

## 🚀 Configuração do Ambiente

### 1. Clone ou baixe o projeto
```bash
cd selenium_experiments
```

### 2. Crie e ative um ambiente virtual

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Linux/macOS:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure as variáveis de ambiente

1. Copie o arquivo de exemplo:
   ```bash
   cp .env.sample .env
   ```

2. Edite o arquivo `.env` e adicione suas chaves de API:
   ```bash
   GEMINI_API_KEY='sua_chave_do_gemini_aqui'
   OPENAI_API_KEY='sua_chave_da_openai_aqui'
   ```

## 📊 Estrutura do Projeto

```
selenium_experiments/
├── selenium_experiments.ipynb    # Notebook principal
├── requirements.txt              # Dependências Python
├── .env.sample                  # Modelo de variáveis de ambiente
├── .env                         # Suas variáveis de ambiente (criado por você)
├── experimento_selenium_com_html.xlsx  # Planilha com dados dos experimentos
├── html_sites/                 # Arquivos HTML dos sites
│   ├── 1/
│   ├── 2/
│   └── ...
└── selenium_codes/             # Scripts Selenium gerados
    ├── 1/
    ├── 2/
    └── ...
```

## 🔧 Execução do Notebook

### 1. Ative o ambiente virtual
**IMPORTANTE:** Sempre ative o ambiente virtual antes de executar o notebook:

```powershell
.\venv\Scripts\Activate.ps1
```

### 2. Abra o Jupyter Notebook ou VS Code
```bash
# Para Jupyter Notebook:
jupyter notebook selenium_experiments.ipynb

# Para VS Code:
code selenium_experiments.ipynb
```

### 3. Execute as células em ordem
1. **Célula 1:** Importações das bibliotecas necessárias
2. **Célula 2:** Função para criar prompts para a IA
3. **Célula 3:** Configuração do cliente Gemini e função principal
4. **Célula 4:** Função para extrair HTML relevante de arquivos MHTML
5. **Célula 5:** Carregamento da planilha de experimentos
6. **Célula 6:** Loop para gerar scripts (comentado para teste)
7. **Célula 7-8:** Funções de estimativa de tokens
8. **Célula 9:** Loop principal com barra de progresso

## 🎯 Funcionalidades

### Geração de Scripts Selenium
- Lê uma planilha Excel com ações, URLs e sites
- Processa arquivos HTML/MHTML dos sites
- Usa IA para gerar scripts Selenium personalizados
- Salva os scripts em diretórios organizados por ID

### Processamento de HTML
- Remove elementos desnecessários (scripts, styles, meta, etc.)
- Filtra apenas elementos interativos relevantes
- Reduz o tamanho do HTML para otimizar o uso da API

### Controle de Tokens
- Estima o número de tokens antes de enviar para a IA
- Pula arquivos que excedem o limite de 1 milhão de tokens
- Salva versões compactadas dos HTMLs

## ⚠️ Observações Importantes

1. **Ambiente Virtual**: Sempre ative o ambiente virtual antes de executar o notebook
2. **Chaves de API**: Configure corretamente as chaves no arquivo `.env`
3. **Limites de API**: O projeto respeita limites de tokens do Gemini
4. **Chrome Driver**: Certifique-se de ter o Chrome instalado para executar os scripts gerados

## 🔍 Troubleshooting

### Erro de importação de módulos
```bash
# Verifique se o ambiente virtual está ativado
# Reinstale as dependências se necessário
pip install -r requirements.txt
```

### Erro de API
```bash
# Verifique se as chaves estão corretas no arquivo .env
# Teste a conectividade com a API
```

### Problemas com Selenium
```bash
# Instale ou atualize o ChromeDriver
# Verifique se o Chrome está instalado
```

## 📝 Logs e Saídas

- Scripts gerados são salvos em `selenium_codes/{ID}/script.py`
- HTMLs processados são salvos em `selenium_codes/{ID}/html_reduzido.html`
- O progresso é exibido em tempo real com barra de progresso

## 🤝 Contribuição

Para contribuir com o projeto:
1. Ative o ambiente virtual
2. Faça suas modificações
3. Teste no notebook
4. Documente as mudanças

---

**Nota**: Este projeto faz parte de experimentos de mestrado em automação web com IA.
