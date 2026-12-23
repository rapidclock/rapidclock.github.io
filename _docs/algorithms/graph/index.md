---
permalink: /algorithms/graph/
title: Graphs
layout: section
description: Places and the connections between them. Explore them, put them in order, find the shortest way, connect everything cheaply, and see who can reach whom.
---

If you do not know yet how a graph is stored, begin with the page about [graphs](/data-structures/graphs/) as a data structure.

Take the first page seriously. All the others are variations of it: the same loop with a heap instead of a queue is Dijkstra's algorithm, and the same walk with one more line gives a topological order. Which one do you need?

| Your question | Page |
| --- | --- |
| What can be reached? What is the way with the fewest steps? | [Breadth-first and depth-first search](/algorithms/graph/traversals-bfs-dfs/) |
| In which order, if some things must come before others? | [Topological sort](/algorithms/graph/topological-sort/) |
| What is the shortest way, if steps cost different amounts? | [Dijkstra](/algorithms/graph/dijkstra/) |
| The same, but there are keys, vouchers or a tank, or no map at all? | [When a node is a state](/algorithms/graph/when-a-node-is-a-state/) |
| What if some steps give something back? | [Bellman-Ford](/algorithms/graph/bellman-ford/) |
| From **everywhere** to everywhere, with few places? | [Floyd-Warshall](/algorithms/graph/bellman-ford/#step-5-from-everywhere-to-everywhere) |
| How do I connect everybody as cheaply as possible? | [Minimum spanning tree](/algorithms/graph/minimum-spanning-tree/) |
| Who can reach each other, there and back? | [Strongly connected components](/algorithms/graph/strongly-connected-components/) |
