# Fornskrift

Write Swedish and English in runes and other old scripts, and read them back.

![Fornskrift with a sentence written in Elder Futhark](screenshot.png)

Type in either box and the other one follows. Fornskrift respells your text with old signs. It does not translate into Old Norse, Egyptian or any other language.

## Scripts

- **Runes:** Elder Futhark, Younger Futhark (long-branch and short-twig), staveless runes, medieval runes, Dalecarlian runes, Anglo-Saxon Futhorc, and Tolkien's runes from *The Hobbit*
- **Others:** Ogham, Gothic, Etruscan, Phoenician, Egyptian hieroglyphs, Old Persian cuneiform, Old Hungarian, Glagolitic

Every script has a short history, some curiosities and a table of its signs. When you read signs back, the app compares them with a word list, suggests the commonest word that fits, and lets you pick another. You can also save the signs as an image. The app has a light and a dark appearance.

## Get it

- **Any computer:** [download Fornskrift-browser.zip](https://github.com/MisguidedFaun/Fornskrift/raw/main/Fornskrift-browser.zip), unzip it and open `Fornskrift.html` in a browser.
- **Windows:** [download Fornskrift.exe](https://github.com/MisguidedFaun/Fornskrift/raw/main/Fornskrift.exe) and double-click it. It is the same app, opened in your default browser. With Edge or Chrome it gets a window of its own. The program is not signed, so Windows may warn you the first time.

Nothing needs to be installed, and the app works without internet.

## På svenska

Fornskrift skriver svenska och engelska med runor och andra gamla skrifttecken, och läser tillbaka dem. Om du har Windows: [ladda ner Fornskrift.exe](https://github.com/MisguidedFaun/Fornskrift/raw/main/Fornskrift.exe) och dubbelklicka på den. Annars: [ladda ner Fornskrift-browser.zip](https://github.com/MisguidedFaun/Fornskrift/raw/main/Fornskrift-browser.zip), packa upp den och öppna `Fornskrift.html` i webbläsaren. Inget behöver installeras och appen fungerar utan internet.

## Support

If you like Fornskrift, you can [support it on Ko-fi](https://ko-fi.com/misguidedfaun).

## Build it yourself

You need Python 3 with `fonttools`, `brotli` and `pillow`, and the Google Noto fonts in `/usr/share/fonts/truetype/noto` (`fonts-noto-core` on Debian and Ubuntu). In the `source` folder:

```
python3 build.py
```

This writes `Fornskrift.html`. The Windows program is built with Mono:

```
mcs -target:winexe -win32icon:app.ico -resource:Fornskrift.html -out:Fornskrift.exe Launcher.cs
```

## Rights

© 2026 MisguidedFaun. All rights reserved, except for the word lists and fonts, which have their own licenses. See [THIRD-PARTY.md](THIRD-PARTY.md).
