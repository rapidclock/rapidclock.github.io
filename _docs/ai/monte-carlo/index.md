---
title: "Monte Carlo Methods"
layout: section
permalink: /ai/monte-carlo/
description: "Answer hard questions by sampling: estimate with error bars, simulate real systems, squeeze more from each sample, draw from distributions you can only evaluate, and use sampling to search, decide and learn. Three guided projects, from option pricing to comparing two models."
---

Some quantities are too tangled to calculate and easy to simulate. Monte Carlo methods estimate them by running the random process many times and averaging. That one idea prices derivatives, designs reactors, renders films, fits Bayesian models, plays Go and trains language models, and this section builds it from the first die roll to the methods in use in 2026.

Read it in order the first time. **Foundations** (four pages) is the method itself: estimate, put an error bar on the estimate, and get the random numbers right. **Simulation** (three pages) applies it to systems and to data you already have. **Efficiency** (three pages) gets the same accuracy from fewer samples: half as many with the simplest tricks, a hundredth or less when the problem suits the method. **Sampling hard distributions** (six pages) covers Markov chain Monte Carlo, the tool behind Bayesian statistics, and particle filters. **Search, decisions and learning** (four pages) shows sampling used to optimise, to play games and to train agents. Three **projects** then combine the methods on real problems, and a closing guide says which method to reach for.

To start, you need the track's [maths pages](/ai/math/) on probability and on averages and spread. Three more maths pages were written for this section: [Distributions as Curves](/ai/math/continuous-distributions/), [Two Variables Together](/ai/math/joint-distributions/) and [Markov Chains](/ai/math/markov-chains/). The later pages need more, and each one lists what it uses at the top. From Hamiltonian Monte Carlo onwards that includes [derivatives and gradients](/ai/math/derivatives-and-gradients/). Monte Carlo Tree Search builds on [Game Trees](/ai/search/game-trees/). Gradients Through Randomness uses [gradient descent](/ai/math/gradient-descent/), [softmax](/ai/math/softmax-and-likelihood/) and [entropy](/ai/math/entropy-and-cross-entropy/).

In a hurry? Five pages are ones every engineer can use next week: the first two Foundations pages, then [Sampling from Any Distribution](/ai/monte-carlo/sampling-from-distributions/), [Simulating a System](/ai/monte-carlo/simulating-systems/) and [The Bootstrap](/ai/monte-carlo/bootstrap/).
