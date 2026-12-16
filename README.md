# Simulação de ransomware e keylogger com Python

Projeto educacional desenvolvido para estudar conceitos de ransomware, keylogger e medidas de prevenção, usando um laboratório local e controlado.

## Escopo da simulação

### Ransomware didático
- Cria arquivos de texto fictícios dentro de `sandbox/originals/`.
- Criptografa somente cópias desses arquivos com Fernet (`cryptography`).
- Salva as cópias em `sandbox/encrypted/` e permite restaurá-las em `sandbox/restored/`.
- Mantém os originais intactos e exige um marcador de laboratório antes de operar.
- Gera apenas uma mensagem de resgate fictícia.

### Keylogger didático
- Abre uma janela visível e exige consentimento explícito.
- Registra somente as teclas digitadas na caixa de texto da própria janela.
- Não captura o teclado global, não monitora outros aplicativos, não se oculta e não transmite dados.

## Execução no Windows

Na pasta do projeto, execute:

```powershell
python -m pip install -r requirements.txt
python .\scripts\criar_arquivos_teste.py
python .\scripts\ransomware_simulado.py encrypt
python .\scripts\ransomware_simulado.py decrypt
python .\scripts\keylogger_simulado.py
```

Para o keylogger didático, marque o consentimento na janela e digite somente uma frase fictícia. Não digite senhas ou dados pessoais.

## Resultados reais da execução

Os testes foram executados localmente no computador do estudante em 16/12/2026, com Python 3.15.3 e Windows NT 10.0.26300.0.

- Três cópias de arquivos fictícios foram criptografadas e três foram restauradas.
- A validação SHA-256 confirmou igualdade entre os arquivos originais e restaurados nos três casos.
- O teste do registrador de teclas foi realizado na janela visível, com frase fictícia e consentimento.

As evidências da execução estão em [results/](./results/), incluindo o CSV de hashes e o registro de teclas produzido durante o teste. O relatório detalhado descreve o ambiente, os resultados e as limitações.

## Estrutura

- `scripts/`: criação de arquivos de teste, ransomware simulado e keylogger simulado.
- `docs/`: conceitos, funcionamento, defesa e uso responsável.
- `results/`: evidências reais e relatório da execução.
- `logs/`: documentação dos logs locais gerados durante a execução.
- `images/`: local reservado para capturas de tela reais.

## Segurança e limitações

Este repositório é uma simulação educacional, não uma ferramenta operacional de ataque. O ransomware atua somente em cópias dentro da sandbox fixa. O keylogger funciona somente dentro da janela visível, após consentimento. Não foram implementadas furtividade, persistência, captura global de teclado nem exfiltração por rede ou e-mail.

A chave Fernet e os arquivos da sandbox são gerados localmente e permanecem fora do Git. Não publique `sandbox/.chave_demo.key`, arquivos da sandbox, ambientes virtuais ou dados pessoais.

## Apoio de IA

Foi utilizada inteligência artificial como apoio para estruturar o projeto, revisar os exemplos e preparar a documentação. Os testes e evidências apresentados em `results/` foram gerados durante a execução local do estudante.

## Referências

- [Python](https://docs.python.org/3/)
- [cryptography — Fernet](https://cryptography.io/en/latest/fernet/)
- [tkinter](https://docs.python.org/3/library/tkinter.html)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
