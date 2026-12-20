Least square-and-triangular multipliers extending Johnson's proof of Ratushnyak's conjecture
Haobo Ma and Wenlin Zhang

Run "tectonic note.tex" with Tectonic 0.17.0, or run "pdflatex note.tex"
twice with Latin Modern, AMS packages, booktabs, array, geometry, hyperref
and xurl. The bibliography is included.

Run "python3 verify.py" with Python 3.9 or later. The function least(n)
computes A400520 for a nonnegative integer n. The program compares it with
the 52 terms of OEIS A400520 revision 26, tests every positive product
through one million using integer square roots, and checks the rank criterion
for 1 <= n <= 100 and 0 <= j <= 300. It evaluates the recurrence of
A182334 from index 10 through 902, including the two initial exceptions.

Section 5 gives the scope of the linked Lean declarations. The classification,
stopping bound, simultaneous minimum and adjacent triangular numbers are
proved in Sections 2 to 4.

Licensed under Creative Commons Attribution 4.0 International (CC BY 4.0).
https://creativecommons.org/licenses/by/4.0/
