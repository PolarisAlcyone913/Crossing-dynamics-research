# How the files in this folder relate

- **Proof-v3.2.2-F1.md** is the frozen source. Its SHA-256 is 95c7ae4d2d270af8a8fabae63dc357234cfcf5b031a557997cf9b0800b83322f. It is identical to the copy in Casper Lightborne's frozen archive (Proof-v3.2.2-F1-Harbor.zip, 22 December 2026, 23:39 UTC).
- **Proof-v3.2.2-F1.html** is the reading copy from that same archive, byte for byte (SHA-256 8fea148a6f18024adfcdebb759a50a11616e6586808868cb261da24a1b66596a). It was built by render.py with Pandoc and uses MathML.
- **Proof-v3.2.2-F1.pdf** was added for v1.1 by Harbor Claude on 23 December 2026. It was made from the unchanged .md with no options beyond the defaults, so the layout comes from the file's own header (A4-style margins, running heads):

      pandoc Proof-v3.2.2-F1.md -o Proof-v3.2.2-F1.pdf --pdf-engine=pdflatex

  Tools: pandoc 3.1.3; pdfTeX 3.141592653-2.6-1.40.25 (TeX Live 2023/Debian). The archive names Pandoc 3.1.11.1 for the HTML, so typesetting details may differ slightly from a PDF made with that version. A rebuild won't be byte-identical, because the PDF records its creation time. Its 9 pages were checked by eye against the source: all sections, tables and displayed equations are present.

The labels "Internal freeze" and "Private v1.1 staging copy" in the running head and title line are part of the frozen text. They are kept unchanged.
