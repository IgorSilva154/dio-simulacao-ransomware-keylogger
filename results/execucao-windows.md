# Relatório da execução local

## Ambiente

- Data/hora registrada: 16/12/2026 às 11:19:19 (UTC-03:00).
- Fuso horário: E. South America Standard Time.
- Sistema informado pelo Windows: Microsoft Windows NT 10.0.26300.0.
- Python: 3.15.3.

## Simulação de ransomware

O script foi executado nas ações `encrypt` e `decrypt`.

Resultado observado na criptografia:
- Três cópias foram criptografadas: `anotacoes.txt`, `leia-me.txt` e `relatorio.txt`.
- As cópias criptografadas foram gravadas em `sandbox/encrypted/`.
- Foi criada uma mensagem de resgate explicitamente identificada como simulada.
- Os arquivos originais foram preservados.

Resultado observado na restauração:
- Três arquivos foram restaurados em `sandbox/restored/`.
- Os arquivos originais permaneceram intactos.

## Validação de integridade

Foi executada uma comparação SHA-256 entre cada arquivo em `sandbox/originals/` e sua cópia em `sandbox/restored/`.

| Arquivo | Resultado |
|---|---|
| anotacoes.txt | OK — hashes iguais |
| leia-me.txt | OK — hashes iguais |
| relatorio.txt | OK — hashes iguais |

Os valores completos estão em [validacao-restauracao.csv](./validacao-restauracao.csv).

## Keylogger didático

O programa foi aberto em sua janela visível, com consentimento, e foi digitada uma frase fictícia de teste. O registro contém eventos entre 11:17:55 e 11:18:05 (UTC-03:00), incluindo teclas de correção, e está disponível em [keylogger-registro.txt](./keylogger-registro.txt).

A captura ocorreu somente dentro da caixa de texto do próprio programa. Nenhum dado de outros aplicativos foi monitorado.

## Limites e escopo

Esta é uma simulação educacional local. O ransomware atua somente em cópias de arquivos fictícios dentro da sandbox. O exemplo de keylogger não possui captura global, furtividade, persistência ou transmissão de dados. A chave de demonstração e os arquivos da sandbox permaneceram fora deste repositório.
