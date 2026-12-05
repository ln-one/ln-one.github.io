---
title: "About"
layout: page
permalink: /about/
---

<div class="page-heading" markdown="0">
<h1>About</h1>
<a class="cv-link" href="{{ site.links.cv | prepend: '/' | relative_url }}">{% include icon.html name="cv" %} View CV <span>PDF</span></a>
</div>

<div class="biography" markdown="0">{% include biography.html %}</div>

{% include research-interests.html %}

## Education

<div class="education-entry" markdown="0">
<div class="education-heading">
<h3><a href="{{ site.institution_url }}">{{ site.institution }}</a></h3>
<p class="education-date">{{ site.data.profile.education.start }} – {{ site.data.profile.education.end }} <span>(expected)</span></p>
</div>
<p class="education-degree">{{ site.data.profile.education.degree }}</p>
<p>{{ site.data.profile.education.school }}</p>
<p class="education-location">{{ site.data.profile.education.location }}</p>
</div>

## Academic service

<ul class="academic-service-list" markdown="0">
  <li>
    <a class="service-venue" href="https://www2027.thewebconf.org/">WWW 2027</a>
    <span>Served as a peer reviewer for research submissions to the 2027 ACM Web Conference.</span>
  </li>
</ul>
