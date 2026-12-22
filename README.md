# Play Language Translator

Translate text into Swedish play languages with the [web app](https://jonnywdeveloper.github.io/Python_Traduce_Robbers_Language/). Text and files are processed locally in the browser.

The web app is a static GitHub Pages site. For local development, run `python3 -m http.server` and open `http://localhost:8000/`. Run the tests with `node --test translator.test.mjs`.

The Python program can also be used from the command line:

```sh
python3 sprak.py --lang ro "Hello world"
python3 sprak.py --lang sv --file text.txt
python3 sprak.py --help
```
