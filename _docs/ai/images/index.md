---
title: "Image Models"
layout: section
permalink: /ai/images/
description: "How machines see pictures and make them: from pixels and patches to detection, diffusion and text-to-image, with the data work, the tests and a complete generator you train on a public dataset."
---

A picture is a grid of numbers. These pages teach a network to recognise what is in it, and then the harder thing: to make one that never existed.

The first five pages are about seeing. The next four build up a text-to-image model one part at a time. Then come the parts that decide whether yours is any good: data, tests, the project and what changes at full size.

If you mainly want to **make** pictures, read Images as Data, PyTorch for This Track, and go on from Image Autoencoders. Put in Vision Transformers before Text to Image, because modern generators cut their pictures into the same patches. If you want to **analyse** them, the first five are your path, and Evaluating Image Models can wait.

You need [Training in Practice](/ai/neural-networks/training-in-practice/), [Convolutional Networks](/ai/neural-networks/convolutional-networks/) and [The Transformer](/ai/transformers/transformer-architecture/). From here on some programs use PyTorch, because writing every gradient by hand has done its teaching.
