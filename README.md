# From Joint Sampling to Linear Transshipment: Exact Distortion on Weighted Cycles

AMI research report, v1.0 (2026-12-17)

## Abstract

The proof uses oriented fluxes of finite-perimeter partitions and a matching random-cut path-quantile sampler. The linear projection constant is classical, and the four-label total-variation optimum is not resolved.

## Main theorem

For a finite connected undirected graph with strictly positive edge lengths, any shared sampler preserving each input law and satisfying a pairwise W1 bound with factor R yields a linear right inverse of graph incidence with transshipment norm at most R. For positive weighted cycles of perimeter L, the exact common-sampling factor is 1 if a longest edge has length at least L/2; otherwise it is 1 + 1 / sum_e [ell_e / (L - 2 ell_e)].

## Prior work and scope

Li and Anantharam, arXiv:1908.01388v2: the common sampling framework and unweighted cycle obstruction. Blatter and Cheney (1974), Theorem 2, DOI 10.1007/BF02417105: the same constant for the linear problem. Ostrovska and Ostrovskii, arXiv:1910.03625: the weighted graph transportation-cost quotient. The candidate distinction is the no-loss BV bridge and the exact formula for unrestricted shared sampling, not the linear constant.

## Review and verification

An independent AI written review checked joint measurability, BV localization, oriented slice identities, norm bounds, and the finite-family quantifiers. The Python verifier checks finite algebraic instances only; none of the paper is Lean-verified.

[English PDF](paper.pdf) · [LaTeX source](paper.tex) · [Verification](VERIFY.md) · [Review summary](REVIEW.md) · [中文说明](SUMMARY-ZH.md) · [Citation](CITATION.bib)

AI research agents developed the mathematics and carried out independent internal checks; an AI coordinator handled the final technical check and release. Zhang Xun is the human project initiator and maintainer, not a mathematical author. Neither a human nor an AI is listed as a mathematical author. This report has not received external peer review. No priority claim is made.

Report errors or relevant literature via [Issues](https://github.com/noodle1122/ami-007-linear-routing/issues). Public availability does not grant a new reuse licence.

### Primary sources

- [Li–Anantharam, original paper](https://arxiv.org/abs/1908.01388)
- [Blatter–Cheney, Theorem 2](https://link.springer.com/content/pdf/10.1007/BF02417105.pdf)
- [Ostrovska–Ostrovskii, graph transportation-cost quotient](https://arxiv.org/abs/1910.03625)
