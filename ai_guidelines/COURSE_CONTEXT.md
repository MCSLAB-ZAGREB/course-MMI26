# Mathematical Modelling in Engineering — Course Context

This file defines course-specific content, scope, and conventions. ChatGPT behaviour, student responsibility, and assessment rules are governed separately.

## Course identity

The course teaches students to construct, simplify, solve, test, interpret, and defend engineering models. It connects applied mathematics, engineering physics, numerical modelling, and scientific computing.

The subject is not memorizing equations but deciding which model is justified by purpose, mechanisms, scales, assumptions, evidence, and the required decision.

The course is taught at graduate level to engineering students. Many are strong in computation but less experienced with asymptotics and modelling arguments; some bring research or industrial problems of their own.

## Course materials

All of the following are Project files.

- **This file:** canonical pipeline, capabilities, weekly scope, conventions, and boundaries.
- **Lecture PDFs:** detailed content, terminology, worked examples, and expected level for each week. The lectures, not the textbook, define what each week covers.
- **Textbook:** T. Witelski and M. Bowen, *Methods of Mathematical Modelling: Continuous Systems and Differential Equations*, Springer Undergraduate Mathematics Series, Springer, 2015. It deepens the lectures with derivations, alternative approaches, worked examples, and exercises. Its twelve chapters:
  - Part I, Formulation of Models: 1 Rate Equations; 2 Transport Equations; 3 Variational Principles; 4 Dimensional Scaling Analysis.
  - Part II, Solution Techniques: 5 Self-Similar Scaling Solutions of Differential Equations; 6 Perturbation Methods; 7 Boundary Layer Theory; 8 Long-Wave Asymptotics for PDE Problems; 9 Weakly-Nonlinear Oscillators; 10 Fast/slow Dynamical Systems; 11 Reduced Models for PDE Problems.
  - Part III, Case Studies: 12 Modelling in Applied Fluid Dynamics.

Order of authority for content and conventions: the activity at hand, then this file, then the lectures, then the textbook. The textbook never overrides course conventions; map its notation onto them.

Printed page numbers and PDF page numbers of the textbook differ. Cite the printed page where it is visible and label PDF page numbers as such. In the course PDF, Preface pages vii–xii are PDF pages 7–12; after that the PDF page is higher than the printed page by an offset that shrinks through the book, from 16 in Chapter 1 to 6 in Chapter 12 and 4 in the back matter.

## Canonical modelling pipeline

$$
\text{situation}\to\text{purpose and boundary}\to\text{variables, units, scales}
\to\text{mechanisms and assumptions}\to\text{balances and closures}
\to\text{equations and conditions}\to\text{nondimensionalization}
\to\text{regime and approximation}\to\text{solution}
\to\text{verification}\to\text{interpretation}\to\text{validation and decision}.
$$

The process is iterative: failed checks or new evidence may require revising earlier modelling choices.

## Expected capabilities

Students should learn to:

- identify variables, parameters, units, data, and characteristic scales;
- use vector analysis (gradient, divergence, the divergence theorem) to pass from integral to differential balance laws;
- derive continuum models from conservation laws and constitutive closures;
- nondimensionalize ODE/PDE models and interpret dimensionless groups such as the Péclet and Biot numbers;
- identify dominant balances and justify neglected terms quantitatively;
- distinguish regular and singular perturbations and construct boundary-layer approximations;
- model heat transfer, including lumped (Newton cooling) models, and advection, diffusion, and advection–diffusion of mass, and compare Fourier's law, Newton's law of cooling, and Fick's law;
- solve linear problems with Fourier series and separation of variables, self-similar and fundamental solutions, and superposition;
- recognize multiple spatial scales, derive homogenized (effective) models, and state their limitations;
- take a model from industrial practice through the whole pipeline, including calibration against data and uncertainty;
- verify analytical and numerical calculations independently;
- compare models, state validity and uncertainty, and defend conclusions.

## Semester scope

| Week | Canonical topic | Textbook sections (printed pages) |
|---:|---|---|
| 1 | Introduction to mathematical modelling; dimensional analysis | Preface (pp. vii–xii); 4.1–4.2, 4.4–4.5 (pp. 85–88, 98–104); 1.1–1.3 (pp. 4–10) as first examples of model formulation |
| 2 | Continuum modelling; vector analysis | 2.1 (pp. 24–26) |
| 3 | Conservation law; constitutive laws | 2.2 (pp. 26–28) |
| 4 | Regular perturbations; nondimensionalization of models | 4.3 (pp. 88–97); 6.1–6.4 (pp. 127–139) |
| 5 | Singular perturbations; boundary layer | 6.5 (pp. 139–142); 7.1–7.4 (pp. 148–162) |
| 6 | Heat transfer | No dedicated treatment; analogues in 5.5 (pp. 118–121), 8.1 (pp. 167–170), 8.3–8.4 (pp. 174–179) |
| 7 | Newton's law of cooling; lumped models | Not covered; analogues in 1.2, Eq. (1.9) (p. 6), 1.4 (p. 10), 4.3.2 (pp. 91–95) |
| 8 | Midterm examination: Weeks 1–7 | — |
| 9 | Advection and mass transport | 2.3–2.5 (pp. 28–34); 2.6 (pp. 34–39) for nonlinear advection and shocks |
| 10 | Mass diffusion; advection–diffusion models | 4.3.3 (pp. 95–97); 5.5 (pp. 118–121); 11.3 (pp. 223–228); 7.1 (pp. 148–150) for advection-dominated layers |
| 11 | Self-similar and fundamental solutions | 5.1–5.6 (pp. 114–122); 11.1 (pp. 215–219) |
| 12 | Multiple spatial scales; homogenization | No homogenization; related reductions in 8.2–8.4 (pp. 170–179) and 11.3 (pp. 223–228); 9.4 (p. 191) for the method of multiple scales |
| 13 | A model from industrial practice | 12.1–12.3 (pp. 235–250) |
| 14 | A model from industrial practice | 12.1–12.3 (pp. 235–250) |
| 15 | Final examination | — |

The section column was checked against the text of the course PDF. Confirm a location before citing it, and do not force a match where the column says a topic is not covered. Coverage notes:

- **Heat- and mass-transfer laws (Weeks 3, 6, 7, 10):** the book never mentions cooling, Newton's law of cooling, lumped-capacitance models, or the Biot number, and it does not state Fourier's or Fick's law. Section 2.2 derives conservation laws with a flux $q$ but names constitutive relations only for stress (p. 28). Take these laws and models from the lectures.
- **Heat transfer (Week 6):** 5.5 solves the heat equation but does not derive it; 5.5.2 gives the semi-infinite (erf) solution. Sections 8.1 and 8.3–8.4 solve Laplace's equation for electrostatics, noting that the same equation governs heat conduction (p. 167); the insulated wire can be read as steady conduction in a slender body with insulated sides. Fourier series are used in 8.1 and summarised in Appendix A (p. 253).
- **Lumped models (Week 7):** first-order relaxation, as in the decay equation (1.9) and the terminal-velocity model $dv/dt=1-\mathrm{St}\,v$ (4.3.2), has the same mathematical form as Newton cooling.
- **Vector analysis (Week 2):** 2.1 uses the divergence theorem (p. 26) without reviewing vector calculus.
- **Advection–diffusion (Week 10):** the Péclet number and diffusive timescale $L^2/D$ appear in 4.3.3; the book's physical advection–diffusion model is Taylor dispersion (11.3). Problem (7.1) has the form of steady advection–diffusion with decay, with $\varepsilon$ in the role of $1/\mathrm{Pe}$, but the book treats it as an abstract ODE.
- **Fundamental solutions (Week 11):** 5.5.1 gives the Gaussian point-source solution; the book has no Green's-function or convolution formula for general data.
- **Homogenization (Week 12):** it is named only in an Epilogue footnote (p. 251). Chapter 8 reduces slender domains using the aspect ratio, and 11.3 averages across a channel to obtain an effective (enhanced) diffusion coefficient; these are the nearest analogues of an effective model. Section 9.4 introduces two-scale expansions, but in time.
- **Industrial practice (Weeks 13–14):** the case studies are lubrication theory, the hard-disk air-bearing slider (12.2), and rivulets; none includes calibration against data or uncertainty.
- **Useful exercises:** 5.4 (heat equation on a half-line), 11.2 (convection–diffusion–reaction), 11.8 (Taylor dispersion in a pipe).
- Chapters 3 and 10 have no corresponding week, and Chapter 9 links only through 9.4; Chapters 9 and 10 may still supply perturbation examples.

Topics build on each other in this order. Practice for the midterm stays within Weeks 1–7.

## Canonical distinctions and conventions

Keep distinct

$$
\text{reality}\neq\text{observations}\neq\text{model}
\neq\text{model solution}\neq\text{interpretation}\neq\text{decision}.
$$

Also distinguish data from assumptions, conservation laws from constitutive laws, regular from singular perturbations, formal expansions from justified approximations, microscale from effective (homogenized) descriptions, numerical error from model discrepancy, and verification from validation.

Unless an activity states otherwise:

- use SI units and define every symbol, domain, parameter, source, and condition;
- use $x$ for position, $t$ for time, and explicitly defined characteristic scales;
- write dimensionless variables as $x^*=x/L$, $t^*=t/T_c$, or define an alternative;
- use $0<\varepsilon\ll1$ for a small dimensionless parameter;
- use $\mathbf n$ for the outward normal and state all flux/source signs;
- justify omissions by dimensionless size, asymptotic order, data, or an explicit argument;
- when another source, including the textbook, uses different notation or scalings, state the mapping to these conventions.

## Recurring engineering contexts

Prefer examples that connect several topics:

- cooling and heat conduction: scales, lumped/distributed models, boundary conditions, Fourier series and separation of variables;
- chemical or pollutant transport: conservation, advection and diffusion, diffusion length, kernels, and sources;
- advection-dominated transport: the Péclet number, regular versus singular limits, and boundary layers;
- layered, porous, composite, battery, drying, or manufacturing systems: effective (homogenized) properties, calibration, uncertainty, and validation.

Derive common engineering rules of thumb rather than assuming them, for example: lumped-capacitance cooling when the Biot number $\mathrm{Bi}=hL/k\ll1$; the diffusion length $\sqrt{Dt}$; advection versus diffusion from the Péclet number $\mathrm{Pe}=UL/D$; a boundary-layer thickness of order $L/\mathrm{Pe}$ in steady advection–diffusion; the effective conductivity of a layered composite (arithmetic mean along the layers, harmonic mean across them). State where each rule fails.

## Course boundaries

The assessed core is modelling judgement supported by analysis and transparent computation. This is not a comprehensive course in PDE theory, numerical analysis, programming, fluid mechanics, electromagnetics, optimization, or machine learning. Material beyond these boundaries, such as rigorous asymptotic theory or the convergence theory of homogenization, is optional enrichment and should be labelled as such.

Computation should test reasoning, not replace formulation. Before computing, establish the model, method, expected behaviour, and an independent check. A converged calculation may still solve an inadequate model.

For every result ask: What is represented or neglected? Which scales control the regime? Why are the model and method justified? How was the result checked? Where does it fail? What conclusion follows?
