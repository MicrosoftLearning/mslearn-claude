---
title: Claude in Foundry
permalink: index.html
layout: home
---

<!--
Change the title above AND IN THE _config.yml FILE (so that the page header in the GitHub Pages site automatically shows the site name).

When you're ready for the labs to be live - make the repo public and enable GitHub Pages publishing from the main branch (in the repo Settings | Pages).
-->

This page lists exercises associated with Microsoft skilling content in [Microsoft AI Skills Navigator](https://aiskillsnavigator.microsoft.com/player?catalogId=module-10534076251820b66ae9dad89e1f9a0090c208df701752e2a5d32d8ef876bdd6&unitId=learn.wwl.claude-in-foundry.introduction)

> **Note**: To complete these exercises, you will need a [Microsoft Azure subscription](https://azure.microsoft.com/free) in which you have sufficient permissions to create and configure the required resources. You will also need sufficient quota and permissions in Micosoft Foundry to deploy Anthropic *Claude* models.


<hr>

{% assign labs = site.pages | where_exp:"page", "page.url contains '/Instructions/Labs'" %}
{% for activity in labs  %}
{% if activity.lab.title %}
### [{{ activity.lab.title }}]({{ site.github.url }}{{ activity.url }})


{% if activity.lab.level %}**Level**: {{activity.lab.level}} \| {% endif %}{% if activity.lab.duration %}**Duration**: {{activity.lab.duration}}{% endif %}

{% if activity.lab.description %}
*{{activity.lab.description}}*
{% endif %}
<hr>
{% endif %}
{% endfor %}
