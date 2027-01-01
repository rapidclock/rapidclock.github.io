---
layout: home
title: CS Cookbook
permalink: /
description: Data structures, algorithms, computer networking, distributed systems, AI, mathematics and programming languages, explained one small step at a time with visuals you can run yourself.
---
{%- comment -%} The words on this page are in _data/home.yml, the drawings in assets/js/home-drawings.js. {%- endcomment -%}
{%- assign numbers = "No,One,Two,Three,Four,Five,Six,Seven,Eight,Nine,Ten,Eleven,Twelve" | split: "," -%}
{%- assign track_count = 0 -%}
{%- for item in site.data.navigation -%}
{%- assign track_key = item.url | remove: '/' -%}
{%- unless item.url == '/' or site.hidden_tracks contains track_key -%}{%- assign track_count = track_count | plus: 1 -%}{%- endunless -%}
{%- endfor %}
<div class="home">
  <h1>Hard ideas, one small step at a time.</h1>
  <p class="home-lede">{{ numbers[track_count] }} tracks of computer science and the mathematics under it. Each lesson starts from a real problem, builds the answer piece by piece, and gives you something to try.</p>

  <section class="home-hero" aria-label="The tracks">
    <ul class="home-tracks">
      {%- for item in site.data.navigation -%}
      {%- assign track_key = item.url | remove: '/' -%}
      {%- if item.url == '/' or site.hidden_tracks contains track_key -%}{%- continue -%}{%- endif -%}
      {%- assign about = site.data.home.tracks[item.url] %}
      <li><a class="home-track" href="{{ item.url | relative_url }}"{% if about %} data-drawing="{{ about.drawing }}"{% endif %}>
        {%- include home-sign.html name=about.drawing -%}
        <span><strong>{{ item.title }}</strong><span>{% if about %}{{ about.line }}{% else %}{{ item.summary | split: ". " | first }}{% endif %}</span></span>
      </a></li>
      {%- endfor %}
    </ul>
    <div class="home-stage">
      <div class="home-paper"><canvas aria-hidden="true"></canvas></div>
      <div class="home-captions">
        {%- for item in site.data.navigation -%}
        {%- assign track_key = item.url | remove: '/' -%}
        {%- assign about = site.data.home.tracks[item.url] -%}
        {%- if about == nil or site.hidden_tracks contains track_key -%}{%- continue -%}{%- endif %}
        <p class="home-caption" data-drawing="{{ about.drawing }}">{{ about.caption }} <a href="{{ about.lesson | relative_url }}">{{ about.lesson_link }}</a></p>
        {%- endfor %}
        <button class="icon-btn home-replay" type="button" aria-label="Play the drawing again" title="Play again"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.2 8a4.8 4.8 0 1 0 1.5-3.5M4.9 1.8v2.9h2.9" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
      </div>
    </div>
    <script>
      // Each visit opens on the next track's drawing. This runs before the page is painted; assets/js/home.js does the rest.
      (function () {
        var hero = document.currentScript.parentNode;
        var rows = hero.querySelectorAll(".home-track[data-drawing]");
        var last = parseInt(localStorage.getItem("cs_home_drawing"), 10);
        var now = last >= 0 ? (last + 1) % rows.length : 0;
        localStorage.setItem("cs_home_drawing", now);
        hero.classList.add("is-live");
        hero.querySelectorAll('[data-drawing="' + rows[now].dataset.drawing + '"]').forEach(function (el) { el.classList.add("is-shown"); });
      })();
    </script>
  </section>

  <section class="home-section" aria-labelledby="starts">
    <h2 id="starts">Start from where you are</h2>
    <ul class="home-starts">
      {%- for start in site.data.home.starts -%}
      {%- assign url = start.url -%}
      {%- assign note = start.note -%}
      {%- if start.route -%}
      {%- assign track = site.data.tracks[start.track] -%}
      {%- assign route = track.routes | where: "id", start.route | first -%}
      {%- assign hours = route.blurb | downcase | split: "about " -%}
      {%- assign hours = hours[1] | split: " hours" | first -%}
      {%- capture url -%}{{ track.root }}?route={{ route.id }}#learning-map{%- endcapture -%}
      {%- capture note -%}{{ route.pages.size }} pages, about {{ hours }} hours{%- endcapture -%}
      {%- endif %}
      <li><a href="{{ url | relative_url }}"><span>{{ start.from }}</span> <span><strong>{{ start.title }}</strong>, {{ note }}</span></a></li>
      {%- endfor %}
    </ul>
  </section>

  <section class="home-section" aria-labelledby="colors">
    <h2 id="colors">One color language, on every page</h2>
    <ul class="color-key">
      <li><span class="viz-swatch is-active"></span><span><strong>Amber</strong> being worked on</span></li>
      <li><span class="viz-swatch is-compare"></span><span><strong>Rose</strong> compared against it</span></li>
      <li><span class="viz-swatch is-done"></span><span><strong>Teal</strong> finished</span></li>
      <li><span class="viz-swatch is-path"></span><span><strong>Blue</strong> the chosen way</span></li>
      <li><span class="viz-swatch is-new"></span><span><strong>Violet</strong> just added</span></li>
    </ul>
  </section>
</div>
