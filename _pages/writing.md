---
layout: personal
title: Writing
permalink: /writing/
description: Technical essays and research notes.
---
# Writing

<p class="subtitle">Technical essays, explanations, and research notes.</p>

{% assign essays = site.posts | where_exp: "post", "post.published != false" %}
{% for post in essays %}
{% unless post.path contains '2023-01-24-first-blog.md' %}
<div class="entry"><time datetime="{{ post.date | date: '%Y-%m-%d' }}">{{ post.date | date: '%b %Y' }}</time><div><h3><a href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></h3><p class="meta">{{ post.description | escape }}</p></div></div>
{% endunless %}
{% endfor %}
