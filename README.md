# Hirano website

Static multilingual Hirano website with React FAQ islands.

Build the FAQ: npm ci && npm run build:faq

## Credits
FAQ component: [Rare UI](https://rareui.com), copyright 2026 Swami Malode.
Used under MIT + Commons Clause + Attribution. See dist/components/Rare-UI-LICENSE.txt.

Footer heat map: [Bencho](https://bencho.dev/licence), used under the MIT licence. See dist/components/Bencho-LICENSE.txt.

### Product detail pages

The four product routes use the original Hirano product pages as their content source, retrieved on 2026-11-10:
- http://www.hirano.com.cn/battery.html
- http://www.hirano.com.cn/chargers.html
- http://www.hirano.com.cn/EnergyStorage.html
- http://www.hirano.com.cn/NewTechnology.html

`python3 scripts/product-pages.py` generates the four detail pages and their English, Chinese, Japanese, and Spanish copy. Source placeholders were omitted. The KMC115 battery's inconsistent published voltage/capacity/energy combination was not repeated in the model table. Preserve the original product imagery; technical maturity stages distinguish production, application expansion, and validation. Product cards and search now use the local detail routes. Enquiry links pass a whitelisted product category to the contact form.

### FAQ guidance

Products and Contact FAQs focus on retrofit assessment, charger compatibility, shift planning, environmental requirements, comparable quotations, pilots, and commercial terms. They do not promise a warranty period, sample availability, delivery time, or local service coverage. General compatibility guidance was checked against Toyota's electric forklift FAQ and Hyster's lithium-ion battery/charger FAQ (2026-11-10). `npm run build:faq` versions the bundle in both HTML pages so returning visitors receive updated copy.

After changes to shared styles, scripts, or SVG assets, run `node scripts/version-site-assets.mjs` before publication to refresh HTML asset fingerprints.

### Navigation motion

Shared CSS opts same-origin pages into native cross-document view transitions. The header and one active-link marker have unique transition names; content crossfades over 240 ms and the 3 px Hirano-blue indicator moves over 320 ms. Links keep native history, anchors, and modifier-click behavior. Unsupported browsers retain ordinary navigation. `prefers-reduced-motion` disables transitions. The marker is rebuilt after a language change.
