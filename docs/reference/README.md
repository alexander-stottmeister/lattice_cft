# Reference

Four pages, meant to be read in this order if you are new to the material.

| page | what it is for |
|---|---|
| [status.md](status.md) | what version 5.2 of the revision proves, what is wrong in the published article, and what is open |
| [notation.md](notation.md) | symbols and conventions, including the three that are easy to get wrong |
| [definitions.md](definitions.md) | the objects the results are about, in words |
| [results.md](results.md) | every numbered statement of the revision, with its page, its status, who has checked it, and a link to the widget that explores it |

`results.md` is generated from the compiled document by `tools/build_reference.py` and must
not be edited by hand; its status words and "checked by" entries are kept in that script. The
other three are written by hand; where they quote a number they name its source.

## Orientation in one paragraph

A conformal field theory is approximated by a chain of lattice models. Two renormalization
groups connect the scales: a **wavelet** one, built from a Daubechies scaling function, which
keeps things local in real space, and a **momentum-cutoff** one, which does not but behaves
better analytically. The Koo–Saleur formula builds candidate Virasoro generators on each
lattice. The theorems say that the chiral components of a boundary-truncated version of those
candidates converge, along the momentum-cutoff group and in the right topology and domain, to the
generators of the continuum theory, and that correlation functions converge with them: those of
the fermions, and those of the Virasoro generators smeared with smooth functions. Version 5.2 of the
revision in this repository states the published theorems in the form in which they hold, quantifies
the hypotheses that the published version left as "sufficiently regular", and adds rates, domains
and an error budget for simulating the theory on a quantum computer. [status.md](status.md) says
what was corrected and what remains open.

## The three documents

- **`free_fermion_cft_v5.tex`** is the revision, version 5.2. Start at its title-page note,
  which says what it is and what it is not.
- **`critical-reread.tex`** is the eight-finding audit of July 2026 that prompted the revision,
  with a note of 1 December 2026 and an addendum of November 2026, revised in December 2026, 11 pages. The July text uses the statement
  numbers of the **published** article and the equation and page numbers of arXiv v3; the addendum
  gives the journal's numbers.
- **`zini-wang-comparison.tex`** is a separate note on one comparison the
  introduction makes, and is where the multiplicity criterion is proved.
