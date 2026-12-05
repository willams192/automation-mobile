# Automação de Testes Mobile - 99

Projeto de automação de testes mobile desenvolvido como atividade prática da disciplina de **Testes Mobile**. O objetivo é validar fluxos funcionais do aplicativo **99 (Corrida e 99 Food)** utilizando Python, Pytest e Appium, seguindo o padrão de projeto *Page Object Model (POM)*.

> **Aviso:** Este projeto foi desenvolvido estritamente para fins acadêmicos e de estudo.

## Tecnologias Utilizadas

- **Python 3** — Linguagem utilizada no desenvolvimento da automação.
- **Pytest** — Framework para estruturação e execução dos casos de teste.
- **Appium** — Ferramenta para automação de aplicações mobile.
- **UiAutomator2** — Driver utilizado para automatizar aplicações Android.
- **Page Object Model (POM)** — Padrão de projeto para organização e reutilização de código.

## Estrutura do Projeto

```text
automation-mobile/
├── conftest.py              # Configurações e fixtures do Pytest
├── pages/
│   ├── basePage.py          # Métodos base e ações genéricas reutilizáveis
│   ├── corridaPage.py       # Elementos e ações do fluxo de Corrida
│   └── foodPage.py          # Elementos e ações do fluxo 99 Food
└── tests/
    ├── test_99_corrida.py   # Cenários automatizados para Corrida
    └── test_99_favoritos.py # Cenários automatizados para Favoritos
```

## Pré-requisitos

Antes de executar os testes, certifique-se de possuir:

- Python 3 instalado.
- Node.js e npm instalados.
- Servidor Appium instalado.
- Driver UiAutomator2 instalado no Appium.
- Emulador Android ou dispositivo físico conectado via USB.
- Aplicativo 99 instalado no dispositivo.
- Android SDK e ADB configurados.

## Configuração do Ambiente

**1. Clone o repositório:**

```bash
git clone URL_DO_REPOSITORIO
cd automation-mobile
```

**2. Crie e ative um ambiente virtual:**

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

**3. Instale as dependências:**

```bash
pip install pytest Appium-Python-Client
```

**4. Instale o driver UiAutomator2 no Appium:**

```bash
appium driver install uiautomator2
```

## Execução dos Testes

**1. Inicie o servidor Appium:**

```bash
appium
```

Por padrão, o servidor Appium utiliza a porta `4723`.

**2. Execute os testes:**

```bash
pytest -v
```

## Configuração do Servidor Appium

O endereço do servidor pode ser configurado pela variável de ambiente `APPIUM_SERVER`.

Caso nenhuma variável seja definida, o projeto utilizará o endereço padrão:

```text
http://127.0.0.1:4723
```

Para utilizar outro endereço no Windows PowerShell:

```powershell
$env:APPIUM_SERVER="http://127.0.0.1:4725"
```

> A variável de ambiente permite executar os testes em diferentes configurações de servidor sem precisar modificar o código-fonte.
