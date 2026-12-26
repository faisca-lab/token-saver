# token-saver

> Tradução do [README em inglês](README.md), a versão de referência (dezembro de 2026).

> Quanto uma sessão de IA que programa gasta de verdade, e o que realmente poupa?

Parte da [faisca-lab](https://github.com/faisca-lab). Primeiros resultados
no Claude Code (Claude Opus), dezembro de 2026; revisão em andamento.

## A resposta curta

Quase tudo o que dá para poupar vem dos **hábitos**, não da forma do texto:

1. **Feche a tarefa e dê `/clear` antes de uma pausa de mais de uma hora.**
   Voltar com o cache vencido custa 32 a 34 vezes a volta com ele quente
   (~US$ 2 numa sessão longa).
2. **Procure e leia trechos, nunca um arquivo grande inteiro** (+55% lendo
   inteiro, +25% por um subagente).
3. **O que fica no contexto é o que custa:** cada token é relido umas 60
   vezes até o `/clear`.
4. **Mande para um arquivo as saídas médias** (de 5 a 30 KB, mais ou
   menos); acima de ~30 mil caracteres a ferramenta já faz isso.
5. **Deixe a sessão longa compactar sozinha:** uma configuração muda o teto
   (de 367 mil tokens para 166 mil ou 258 mil nos nossos testes).
6. **Reescrever em inglês, JSON ou abreviado poupa no máximo 14%**, e
   abreviar por script estraga dados sem avisar.

As salas, com os números, estão em [`rooms/`](rooms/) (em inglês).

## Licença

Código: MIT (`LICENSE`). Texto e dados: CC BY 4.0 (`LICENSE-TEXT.md`).
