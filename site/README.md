# Dedicated peecos product site

This directory owns the product-facing presentation. Repository root index.html,
when present, remains the canonical technical master. The static build publishes
the landing page at the Pages root and copies the unchanged master to master.html.
Existing root fragments forward to the master with JavaScript; without it, the
visible master link provides direct access. All product content/navigation and
local font assets work without JavaScript or third-party runtime requests.

Edit product.json for this product, family.json for related products, template.html
and assets/product.css for presentation. Follow peecos/brand. Run python3 site/build.py
and python3 site/check.py; _site is generated and ignored. GitHub Actions builds
pull requests without deployment and publishes only main. Configure Pages with
GitHub Actions as its source. No custom domain or separate paid host is required.

The source remains useful without the umbrella website's publishing cycle.
Keep release/blueprint/support claims tied to source evidence. A product page does
not activate a VM, named agent, owner binding, grant, provider or model route.

Pattern version 1, December 8, 2026. Shared product inventory and conventions:
https://github.com/peecos/.github/blob/main/product-sites/README.md
Brand basis: peecos/brand eb29c3ba3b2edda8c428874ade7569bfb7119d0e.
Code and styling: Apache-2.0. Original explanatory copy: CC BY 4.0,
Valto Loikkanen / peecos, prepared with AI assistance. Fonts carry their own
bundled SIL Open Font Licenses; font-sources.json records their provenance.
Names/logos retain the repository's existing trademark terms.

The build publishes the site-specific notice and full Apache text, with linked
CC BY terms, font licenses and repository trademark terms at site-licenses.html.
