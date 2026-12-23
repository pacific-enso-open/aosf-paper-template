.PHONY: all figs preview clean distclean

LATEX = pdflatex -interaction=nonstopmode -halt-on-error

all: main.pdf

main.pdf: main.tex aosf.sty references.bib
	$(LATEX) main.tex
	bibtex main
	$(LATEX) main.tex
	$(LATEX) main.tex

figs:
	python3 scripts/plot_style.py

preview: main.pdf
	cp main.pdf preview.pdf

clean:
	rm -f main.aux main.bbl main.blg main.log main.out main.toc main.fls main.fdb_latexmk main.synctex.gz

distclean: clean
	rm -f main.pdf
