---
title: Dynamic Programming
layout: section
permalink: /algorithms/dynamic-programming/
description: Answer small versions of a question first, and none of them twice. From the first coin to problems that nobody has labelled for you, always as a recursion and as a table, with a method for turning one into the other.
---

Dynamic programming is said to need a flash of inspiration. It does not. It needs **one good question**, and there is a method for finding it.

This section teaches the method first, and the famous problems second. The first three pages belong together, so read them in this order. After that, take the families in any order you like. Each one adds a new kind of note to the same idea. The workshop at the end gives you problems without a label, because that is how they come in real life.

Every page works in the same way. It begins with a problem on which the obvious idea fails. Then comes the solution in small steps, and a *recipe card* that sums it up in seven lines. You get both programs, recursive and iterative, in Python, Rust and Go, and a picture that you can run with your own numbers. There is always a step called "Seen from another side". If the first explanation does not click, perhaps that one will.

| In the problem, you see | The page |
| --- | --- |
| a row of things, and "take it or leave it" | [Decisions Along a Line](/algorithms/dynamic-programming/along-a-line/) |
| a budget: weight, money, hours | [Knapsacks](/algorithms/dynamic-programming/knapsack/) |
| a map, or two texts to compare | [Grids and Two Sequences](/algorithms/dynamic-programming/grids-and-sequences/) |
| "after that, you have to wait", "never two in a row" | [States That Switch](/algorithms/dynamic-programming/modes/) |
| cutting, joining, brackets | [Ranges](/algorithms/dynamic-programming/ranges/) |
| a tree, or tasks that wait for each other | [Trees and Graphs Without Circles](/algorithms/dynamic-programming/trees-and-dags/) |
| "at most 20", and every order seems possible | [Subsets](/algorithms/dynamic-programming/subsets/) |
| "in how many ways", "how likely", "who wins" | [Counting, Chance and Games](/algorithms/dynamic-programming/counting-chance-games/) |
| a right answer that comes too late | [Faster and Smaller](/algorithms/dynamic-programming/faster-and-smaller/) |

Only one evening? Read the first three pages, then [Knapsacks](/algorithms/dynamic-programming/knapsack/) and the [Workshop](/algorithms/dynamic-programming/workshop/).

Sometimes you need no table at all, because one choice is always safe. That is the subject of the next section, [Greedy Algorithms](/algorithms/greedy/), and it is much easier to understand when you know this one. Near its end, a second [workshop](/algorithms/greedy/the-whole-path/) trains the whole path for both of them: which one is it, why, and how do you get to the solution?
