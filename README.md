# Hong Kong Landscape Architecture Skills

This repository contains 18 topic guides for Hong Kong landscape architects and project teams. The guides provide checklists and prompts for design reviews, consultant coordination, procurement, and handover. Use them to prepare project documentation and identify questions for the responsible professionals. Confirm statutory requirements and sign-off with the project team.

## Quick start

Open the [podium and rooftop landscape guide](Claude%20Desktop/sub_skills/hk-la-podium-rooftop-on-structure/hk-la-podium-rooftop-on-structure.md). Start with **Verify first** to identify the structural loads and waterproofing requirements to confirm, then use the **Coordination checklist** to prepare for a design review.

To open the same guide in PowerShell, run this from the repository root:

```powershell
Get-Content -Encoding utf8 '.\Claude Desktop\sub_skills\hk-la-podium-rooftop-on-structure\hk-la-podium-rooftop-on-structure.md'
```

## Find a guide

| Task | Guides |
| --- | --- |
| Review statutory and site requirements | [Greenery and open space](Claude%20Desktop/sub_skills/hk-la-pnap-bd-greenery-openspace/hk-la-pnap-bd-greenery-openspace.md), [Tree preservation](Claude%20Desktop/sub_skills/hk-la-tree-tpo-lao/hk-la-tree-tpo-lao.md), [Barrier-free access](Claude%20Desktop/sub_skills/hk-la-barrier-free-open-space/hk-la-barrier-free-open-space.md) |
| Coordinate construction details | [Slopes and geotechnical interfaces](Claude%20Desktop/sub_skills/hk-la-slope-geotech-coordination/hk-la-slope-geotech-coordination.md), [Hardscape, drainage, and lighting](Claude%20Desktop/sub_skills/hk-la-hardscape-drainage-lighting/hk-la-hardscape-drainage-lighting.md), [Podiums and rooftops](Claude%20Desktop/sub_skills/hk-la-podium-rooftop-on-structure/hk-la-podium-rooftop-on-structure.md) |
| Plan planting and water management | [Subtropical planting](Claude%20Desktop/sub_skills/hk-la-subtropical-planting-uhi-typhoon/hk-la-subtropical-planting-uhi-typhoon.md), [Blue-green stormwater design](Claude%20Desktop/sub_skills/hk-la-blue-green-stormwater-wsud/hk-la-blue-green-stormwater-wsud.md), [Biodiversity on confined sites](Claude%20Desktop/sub_skills/hk-la-biodiversity-confined-sites/hk-la-biodiversity-confined-sites.md) |
| Assess and document design performance | [BEAM Plus](Claude%20Desktop/sub_skills/hk-la-beam-plus-landscape/hk-la-beam-plus-landscape.md), [Landscape BIM](Claude%20Desktop/sub_skills/hk-la-bim-landscape-integration/hk-la-bim-landscape-integration.md), [Visual impact](Claude%20Desktop/sub_skills/hk-la-visual-impact-assessment/hk-la-visual-impact-assessment.md), [Outdoor thermal comfort](Claude%20Desktop/sub_skills/hk-la-microclimate-outdoor-comfort/hk-la-microclimate-outdoor-comfort.md) |
| Prepare procurement and handover | [Nursery inspection](Claude%20Desktop/sub_skills/hk-la-nursery-procurement-inspection/hk-la-nursery-procurement-inspection.md), [Establishment and maintenance](Claude%20Desktop/sub_skills/hk-la-establishment-maintenance-manuals/hk-la-establishment-maintenance-manuals.md), [Bills of quantities and tenders](Claude%20Desktop/sub_skills/hk-la-bq-tender-market-benchmarking/hk-la-bq-tender-market-benchmarking.md) |
| Coordinate with agencies and communities | [Government and consultant coordination](Claude%20Desktop/sub_skills/hk-la-stakeholder-coordination-govt/hk-la-stakeholder-coordination-govt.md), [Public consultation](Claude%20Desktop/sub_skills/hk-la-public-consultation-district/hk-la-public-consultation-district.md) |

## Use a guide in Claude Desktop

Paste the relevant guide into a chat and ask Claude to apply it to a specific task. For the podium guide, try this prompt:

> Use this guide to draft a coordination checklist for a Hong Kong podium garden. Group the checks by discipline and flag which drawings or specifications are needed to confirm each item.

The [Claude skill definition](Claude%20Desktop/SKILL.md) lists the topic IDs and describes loading guides through the [Python dispatcher](Claude%20Desktop/main.py). In this checkout, the dispatcher looks for `Claude Desktop/hk-landscape-architect/sub_skills/`, while the guides live in `Claude Desktop/sub_skills/`. A `load_sub_skill` request for an existing guide returns a file-not-found error. The custom-skill workflow needs that path mismatch resolved and an end-to-end check in Claude. For platform requirements, see [Anthropic’s guide to custom skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
