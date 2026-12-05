# Automação de Testes Mobile - 99 Food

Projeto de automação de testes mobile desenvolvido como atividade prática da disciplina de **Testes Mobile**. O objetivo é validar fluxos funcionais do aplicativo **99 (Corrida e 99 Food)** utilizando Python, Pytest e Appium sob o padrão de projeto *Page Object Model (POM)*.

> **Aviso:** Este projeto foi desenvolvido estritamente para fins acadêmicos e de estudo.

## Tecnologias Utilizadas

* **Python 3**
* **Pytest** — Framework para estruturação e execução dos casos de teste
* **Appium** — Automação de interface mobile
* **Page Object Model (POM)** — Padrão de arquitetura para organização e reuso de código

## Estrutura do Projeto

```text
automation-mobile/
├── conftest.py              # Configurações e fixtures do Pytest 
├── pages/
│   ├── basePage.py          # Métodos base e ações genéricas reutilizáveis 
│   ├── corridaPage.py       # Mapeamento de elementos e ações do fluxo de Corrida
│   └── foodPage.py          # Mapeamento de elementos e ações do fluxo 99 Food
└── tests/
    ├── test_99_corrida.py   # Cenários de teste automatizados para Corrida
    └── test_99_favoritos.py # Cenários de teste automatizados para Favoritos 

```

## Estrutura do Projeto

Pré-requisitos: Python 3, Servidor Appium rodando, emulador ou dispositivo Android conectado via USB e o aplicativo 99 instalado.

1. Clone o repositório e instale as dependências:
   ```bash
   cd automation-mobile
   pip install pytest && pip install Appium-Python-Client
   ```

2. Com o servidor Appium iniciado (`appium`), execute os testes:
   ```bash
   pytest -v
   ```
