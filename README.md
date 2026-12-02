# 🌡️ Verificador de Temperatura em Python

Meu terceiro projeto de programação! 🎉

Eu digito a temperatura atual e o programa me diz se está muito quente, quente, agradável ou frio.

## Como funciona

| Temperatura | Mensagem |
|---|---|
| 35 ou mais | Muito quente |
| De 25 até menos de 35 | Quente |
| De 16 até menos de 25 | Agradável |
| Menos de 16 | Frio |

## O que eu treinei

- `if` e `elif` com várias faixas de valores
- Operadores de comparação (`>=`, `<`)
- `input()` com `float()` para aceitar números decimais
- A ordem das condições importa: o Python para na primeira que for verdadeira

## Por que usei só `elif` (e não `else`)

Nesse projeto não usei o `else` de propósito: eu prefiro escrever o `elif` com a condição completa. Assim, olhando o código, eu vejo exatamente em que situação cada mensagem aparece, sem precisar deduzir o que sobrou. Para mim, o código fica mais claro e fácil de ler.

## Como rodar

1. Instale o [Python 3](https://www.python.org/downloads/)
2. Baixe o arquivo `verificador_temperatura.py`
3. Abra o terminal na pasta do arquivo e digite:

```bash
python verificador_temperatura.py
```

## Exemplo

```
Digite a temperatura atual: 28
A temperatura esta quente.
```

## O que aprendi com os erros 🐛

No começo, a última condição era `temperatura <= 15`. Só que, se eu digitasse `15.5`, nenhuma condição era verdadeira e o programa não mostrava nada! Aprendi que, com números decimais, é preciso cuidar das "brechas" entre as faixas. Troquei por `temperatura < 16` e o problema sumiu.

## O que vem depois

- [ ] Não quebrar se eu digitar uma letra (`try/except`)
- [ ] Adicionar a faixa "muito frio"
- [ ] Converter entre Celsius e Fahrenheit
- [ ] Repetir o programa com `while` até eu querer sair

---

Feito por **Hygino**, aprendendo um projeto de cada vez 🚀
