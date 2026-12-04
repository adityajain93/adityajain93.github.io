---
layout: personal
title: About
permalink: /
description: Aditya Jain — machine learning, AI safety and research.
---
<div class="bio" markdown="0">
<img class="profile" src="{{ '/assets/img/prof_pic.jpg' | relative_url }}" alt="Aditya Jain" width="116" height="145">
<h1>Aditya Jain</h1>
<p class="subtitle">Machine learning · AI safety · Research</p>
<p>I work on building and understanding machine learning systems, with an interest in AI safety, model evaluation, and interpretability.</p>
<p>I studied computational science at the University of Texas at Austin and engineering at IIT Roorkee. My professional experience includes Meta, SparkCognition, and Ola.</p>
<div class="social-links"><a href="https://github.com/adityajain93">GitHub</a><a href="https://www.linkedin.com/in/adityajain93/">LinkedIn</a><a href="{{ '/cv/' | relative_url }}">CV</a></div>
</div>

<section markdown="0">
<div class="section-heading"><h2>Selected research</h2><a href="{{ '/publications/' | relative_url }}">All research ↗</a></div>
<div class="entry"><time datetime="2020">2020</time><div><h3><a href="https://arxiv.org/abs/2012.10986">Biased Models Have Biased Explanations</a></h3><p class="meta">Fairness and interpretability · arXiv preprint</p><p class="links"><a href="https://arxiv.org/abs/2012.10986">Paper ↗</a></p></div></div>
</section>

<section markdown="0">
<div class="section-heading"><h2>Research interests</h2><a href="{{ '/projects/' | relative_url }}">Projects ↗</a></div>
<p>AI safety and evaluation, machine learning systems, interpretability, and responsible AI.</p>
</section>

<section markdown="0">
<div class="section-heading"><h2>News</h2><a href="{{ '/news/' | relative_url }}">Archive ↗</a></div>
{% assign announcements = site.news | sort: 'date' | reverse %}
{% for item in announcements limit: 5 %}
{% if item.inline == true %}
<div class="entry"><time datetime="{{ item.date | date: '%Y-%m-%d' }}">{{ item.date | date: '%b %Y' }}</time><div>{{ item.content | markdownify }}</div></div>
{% endif %}
{% endfor %}
</section>

<section markdown="0">
<div class="section-heading"><h2>Writing</h2><a href="{{ '/writing/' | relative_url }}">Writing ↗</a></div>
<p class="note">Technical essays and research notes.</p>
</section>
