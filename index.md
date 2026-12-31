---
layout: home
title: CS Cookbook
permalink: /
description: Data structures, algorithms, computer networking, distributed systems and language techniques explained step by step, with visuals you can run yourself.
---
<div class="home">
  <section class="home-hero">
    <div class="home-hero-copy">
      <h1>See how data structures and algorithms actually work.</h1>
      <p>Each topic starts from the problem it solves, builds the idea one step at a time, and lets you run it on your own input. Then it tells you where it shows up in real systems, when to pick it, and when something else is the better call.</p>
      <div class="home-cta">
        <a class="btn btn-primary" href="{{ '/data-structures/' | relative_url }}">Start with data structures</a>
        <a class="btn" href="{{ '/algorithms/' | relative_url }}">Browse algorithms</a>
      </div>
    </div>
    {% include viz.html type="heap" title="Try it: a min-heap" %}
  </section>

  <section class="home-section" aria-labelledby="tracks">
    <h2 id="tracks">Pick a track</h2>
    <p>The data structure, algorithm, networking and distributed systems tracks are ordered so each page builds on the ones before it, and the larger tracks have a map so you can choose your own route. The language track is a practical reference for Python, Rust, and Go.</p>
    <div class="track-grid">
      {% for item in site.data.navigation %}
        {% assign track_key = item.url | remove: '/' %}
        {% if item.url == '/' or site.hidden_tracks contains track_key %}{% continue %}{% endif %}
        <div class="track">
          <h3><a href="{{ item.url | relative_url }}">{{ item.title }}</a></h3>
          {% if item.summary %}<p>{{ item.summary }}</p>{% endif %}
          <ol>
            {% for child in item.children limit: 7 %}
              <li><a href="{{ child.url | relative_url }}">{{ child.title }}{% if child.children %}<span>{{ child.children.size }}</span>{% endif %}</a></li>
            {% endfor %}
          </ol>
          {% if item.children.size > 7 %}<p class="track-more"><a href="{{ item.url | relative_url }}">See all {{ item.children.size }} sections</a></p>{% endif %}
        </div>
      {% endfor %}
    </div>
  </section>

  <section class="home-section" aria-labelledby="colors">
    <h2 id="colors">One color language everywhere</h2>
    <p>Every visual on the site uses the same colors for the same ideas, so you only have to learn them once.</p>
    <ul class="color-key">
      <li><span class="viz-swatch is-active"></span><strong>Amber</strong> The item being worked on right now.</li>
      <li><span class="viz-swatch is-compare"></span><strong>Rose</strong> What it is being compared against.</li>
      <li><span class="viz-swatch is-done"></span><strong>Teal</strong> Finished, settled, or part of the answer.</li>
      <li><span class="viz-swatch is-path"></span><strong>Blue</strong> A route or chosen branch.</li>
      <li><span class="viz-swatch is-new"></span><strong>Violet</strong> Something just added.</li>
    </ul>
  </section>
</div>
