# Lekspråksöversättaren

Översätt text till svenska lekspråk i [webbappen](https://jonnywdeveloper.github.io/Python_Traduce_Robbers_Language/). Text och filer behandlas lokalt i webbläsaren.

Webbappen är en statisk sida för GitHub Pages. För lokal utveckling, kör `python3 -m http.server` och öppna `http://localhost:8000/`. Kör testerna med `node --test translator.test.mjs`.

Python-programmet kan också användas från kommandoraden:

```sh
python3 sprak.py --lang ro "Hej världen"
python3 sprak.py --lang sv --file text.txt
python3 sprak.py --help
```
