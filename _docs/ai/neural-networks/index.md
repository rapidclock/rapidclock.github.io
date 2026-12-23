---
title: "Neural Networks"
layout: section
permalink: /ai/neural-networks/
description: "Take one neuron apart, connect a few, and find out how the blame for a mistake reaches every weight. Then write it all yourself, and go on to convolutions, embeddings, memory and an adversary."
---

A neural network is one small part, the neuron, repeated many times, plus one method, backpropagation, that makes the whole thing trainable. The first eight pages are a course in those two, and they are meant to be read in order. They take one tiny network and work out every number in it by hand, first forward and then backward. Each idea is then turned into code by the same four steps: numbers, names, loops, arrays. The eighth page is a workshop. **Don't skip it.** You will know that you have understood backpropagation when you have written it from an empty file and your own test says it is right.

Then come two pages on the craft: making a network train, and choosing its layers. Convolutional networks add what is special about images, and embeddings give words their vectors. The three recurrent pages (a network with a memory, LSTM and GRU, sequence to sequence) set up the problem that attention solves. The last page, on generative adversarial networks, stands alone.
