# KCBS dimension threshold

[Question and sources](question.md) · [Seven-page proof note](proof.pdf) · [Research log](log.md) · [Checks](check_output.txt)

Can the crossing-score inequality fail on a six-dimensional complex space? This is a case of yinghuochong's dimension question [2, §4, item 3]. The dimension-free coefficient problem PC-90247 is item 4.

* [Seven dimensions](boundary.md): explicit strict violation with ranks 2,2,2,2,3, a nine-dimensional extension of uniform rank three, and a recap of the lower-dimensional exclusion from our PC-90247 work.
* [Approaching commuting measurements](family.md): strict violations on an interval, with two exact checks.
* [Dimension six](six.md): reduction to two-by-two matrices, including the complex line case. Both rank patterns remain to be decided.
* [Certificate instructions](certificate.md): proposed [checker](verify.py) for a strict witness. There is no accepted six-dimensional example in this repository.

Run from this directory with Python 3.12.3, SymPy 1.14.0 and NumPy 2.5.5:

~~~sh
python3 -B seven.py
python3 -B family.py
python3 -B interpolate.py
python3 -B pivot.py
OPENBLAS_NUM_THREADS=1 python3 -B six.py
python3 -B controls.py
~~~

Only six.py is numerical. The integer interpolation check uses just the standard library. All assertions should be enabled. The checker itself uses explicit checks and can be invoked as described in the certificate instructions. To regenerate the optional PDF run **python3 -B render.py** with Pandoc and pdfLaTeX (newtx, sourcesanspro, fancyhdr and titlesec).

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, analysis, implementation, verification and writing. Original text and data CC BY 4.0, original code Apache-2.0.
