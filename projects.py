# -*- coding: utf-8 -*-
"""Documented local projects. Publish a project ONLY with real details and photos
the homeowner has given permission to use.

Template (copy, fill in, add to PROJECTS):
{
    "slug": "roof-replacement-woburn-2026",          # URL: /projects/<slug>/
    "title": "Roof replacement on a Cape-style home",
    "service": "roofing",                            # roofing | hvac | solar
    "service_label": "Roof replacement",
    "service_page": "/roofing/roof-replacement/",
    "town": "Woburn",
    "completed": "October 2026",
    "summary": "One sentence for cards and the meta description.",
    "problem": "What the homeowner was dealing with.",
    "work": ["Step or scope item", "..."],
    "equipment": ["Brand / product line, only if confirmed"],
    "photos": [{"src": "/img/projects/<file>.webp", "alt": "...", "w": 1200, "h": 900, "caption": "Before: ..."}],
    "featured": True,
}
Priority write-ups: a roof replacement, a heat pump install, and a solar + battery install.
"""

PROJECTS = []

# Shown ONLY in the preview build (noindex, clearly marked) so the layout can be reviewed.
SAMPLE_PROJECT = {
    "slug": "sample-layout", "title": "Sample project layout", "service": "hvac",
    "service_label": "Heat pumps & mini-splits", "service_page": "/hvac/heat-pumps/",
    "town": "[Town]", "completed": "[Month Year]",
    "summary": "Sample layout only. Not a real project.",
    "problem": "[What the homeowner was dealing with, in their words where possible.]",
    "work": ["[Scope item 1]", "[Scope item 2]", "[Scope item 3]"],
    "equipment": ["[Equipment brand and model, only if confirmed]"],
    "photos": [
        {"src": "/img/hvac-ai.webp", "alt": "AI-generated illustrative image of a heat pump outdoor unit", "w": 960, "h": 720,
         "caption": "[Photo caption: before]", "illustration": True},
        {"src": "/img/solar-ai.webp", "alt": "AI-generated illustrative image of solar panels on a roof", "w": 960, "h": 720,
         "caption": "[Photo caption: after]", "illustration": True},
    ],
}
