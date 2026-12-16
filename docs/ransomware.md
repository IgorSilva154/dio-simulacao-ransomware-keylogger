# Ransomware — conceito e simulação

Ransomware é um tipo de malware que impede o acesso a dados ou sistemas, normalmente por criptografia ou bloqueio, e exige algum pagamento para supostamente devolver o acesso. O impacto não fica restrito ao arquivo afetado: pode interromper processos, gerar indisponibilidade e comprometer cópias de segurança acessíveis.

## O que foi simulado

O script `scripts/ransomware_simulado.py` usa Fernet, uma receita de criptografia autenticada da biblioteca `cryptography`. O teste trabalha apenas com cópias de arquivos `.txt` gerados pelo próprio projeto dentro de `sandbox/`.

Fluxo:

1. `criar_arquivos_teste.py` cria exemplos fictícios e um marcador de laboratório.
2. `ransomware_simulado.py encrypt` cria cópias criptografadas em `sandbox/encrypted/` e uma mensagem fictícia de resgate.
3. `ransomware_simulado.py decrypt` restaura cópias em `sandbox/restored/` usando a chave local.

Os arquivos originais permanecem em `sandbox/originals/`. O script não varre discos, não aceita caminho externo e não remove arquivos.

## Conceitos observados

- Criptografia simétrica: a mesma chave é usada para criptografar e descriptografar.
- Disponibilidade: sem a chave, a cópia criptografada não pode ser restaurada pelo fluxo normal.
- Integridade/autenticidade: Fernet detecta se o conteúdo criptografado foi alterado.
- Recuperação: backups íntegros e testados reduzem o impacto de incidentes.

A chave do laboratório fica em `sandbox/.chave_demo.key` apenas para permitir a restauração didática. Não é um procedimento de gestão de chaves para produção e não deve ser publicada.
