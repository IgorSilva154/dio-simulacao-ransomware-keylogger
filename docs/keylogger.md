# Keylogger — conceito e simulação

Keylogger é uma ferramenta que registra entradas de teclado. Quando usado maliciosamente, pode capturar senhas, mensagens e outras informações digitadas pela vítima. Alguns exemplos abusivos tentam operar de forma oculta, observar outros aplicativos ou enviar os registros para terceiros.

## O que foi simulado

O arquivo `scripts/keylogger_simulado.py` abre uma janela visível. A pessoa precisa marcar uma caixa de consentimento e digitar uma frase fictícia dentro da própria área de texto. O programa registra esses eventos em `logs/teclas_simuladas.txt`.

O exemplo não usa captura global do teclado, não monitora outros programas, não se esconde, não inicia junto com o Windows e não transmite os registros.

## Sobre furtividade e envio por e-mail

Esses comportamentos foram deliberadamente excluídos. Ocultar a captura e enviar automaticamente o conteúdo digitado poderia facilitar coleta de credenciais ou vigilância sem consentimento. Para compreender o risco sem reproduzir essa capacidade, o projeto descreve o cenário e as medidas de detecção e prevenção, sem implementar a exfiltração.
