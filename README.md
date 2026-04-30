# growth-assets

"Growth asset" SEO calculators and generators that rank organically
on Google and monetize via Mediavine/AdThrive ads + affiliate links.

## What's a growth asset?

A small static page that solves one specific question concretely.
Examples: mortgage refi calculator, dog-breed selector, retirement
projector, plant-zone matcher, name generator. Two reasons they work:

1. **They earn backlinks.** Calculators get cited by every blog
   covering the topic.
2. **They satisfy search intent.** Google ranks them above the
   long-form article that buries the calculator below 1500 words.

Reports of single-tool sites at $273/day from a top-3 ranking
(Stormy.ai's Claude Code Directory playbook).

## Pricing models

- **Operator-as-owner** $0; you keep 100% of ad+affiliate revenue
- **DFY build** $499-2999 per calculator (you pay us once, run it forever)
- **Portfolio service** $1,499/mo (we operate 5+ calculators, rev-share)

## What's shipped (v0)

- 2 calculator templates (mortgage refi, retirement savings)
- Static HTML rendering w/ Mediavine ad slot placeholders
- Server-side endpoint stub for the calculation step

## Run

```powershell
cd C:\openclaw-products\growth-assets
python -m venv .venv
.\.venv\Scripts\activate
pip install -e .

growthasset list
growthasset build --out dist/

# Then deploy dist/ to Cloudflare Pages / Vercel / Netlify
# Hook the /api/<slug> endpoints to a serverless function
```

## Roadmap

- [ ] More templates: domain-valuation, college-cost, BMI/macros, salary-comparison, freelance-rate, pet-age-conversion, plant-hardiness-zone
- [ ] Compile Python calculator to JS for fully-static deploy
- [ ] Built-in Mediavine + AdThrive code injection
- [ ] Affiliate-link block (Amazon Associates / Skimlinks rotation)
- [ ] Schema.org JSON-LD for rich snippets
- [ ] PageSpeed >95 on mobile (audit + optimize)
