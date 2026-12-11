# Lumio Builders: what the owner still needs to provide

Each item below is **left off the site** until it is verified. Add it to `CONFIG` in `build.py`, or to `projects.py`, then rebuild.

| # | Item | Where it appears once added | CONFIG key / file |
|---|------|-----------------------------|-------------------|
| 1 | **Real project write-ups.** For each job: town, original problem, work done, equipment, photos, and the homeowner's permission. Start with a roof replacement, a heat pump install, and a solar + battery install. | Homepage "Recent work", /projects/, related service pages | `projects.py` |
| 2 | **Confirm the roof before/after photos** are a Lumio job and that you have permission to use them. Also give the town. | Homepage, Roofing, Projects | — |
| 3 | **Google rating and review count**, exactly as shown on the Google Business Profile | Trust section, Reviews, About | `google_rating`, `google_review_count` |
| 4 | **2–6 genuine review excerpts** (the text exactly as posted, the first name and last initial, the service, and the town if known) | Trust section, Reviews | `reviews` |
| 5 | **Full Google Business Profile URL** (the maps.google.com/... or g.page link, not the share link) | Review links | `google_profile_url` |
| 6 | **License numbers**: MA Construction Supervisor / HIC, electrical, HVAC/sheet metal, whichever apply, and who holds each | Trust section, About, schema | `licenses` |
| 7 | **Insurance**: types carried (general liability, workers' comp) | Trust section, About | `insurance` |
| 8 | **Warranty terms**: workmanship warranty length per service, and who provides it | Trust section | `warranty` |
| 9 | **Massive partnership details**: who designs, sells, finances, permits, installs, services and warranties solar projects | Solar, About, Massive page | text in `content.py` / `build.py` |
| 10 | **Equipment brands** you actually install, e.g. Midea or Tesla Powerwall, only if confirmed | Service pages, projects | `content.py` |
| 11 | **Business hours**, matching the Google Business Profile | Footer, Contact, schema | `hours` |
| 12 | **Public email**, only if the mailbox exists (info@lumiobuilders.com was listed before; unverified) | Footer, Contact, Privacy | `email` |
| 13 | **Response-time promise**, only if the team can meet it every time | Form "what happens next", Thank-you page | `response_time` |
| 14 | **Confirm the 12 service towns** (Woburn, Burlington, Wilmington, Winchester, Reading, Stoneham, Lexington, Arlington, Medford, Melrose, Wakefield, Billerica) | Homepage, Service areas, schema | `service_areas` |
| 15 | **Confirm the 4-step estimate process** matches how the team works | Homepage, every form | `next_steps_list()` in `build.py` |
| 16 | **GA4 Measurement ID**, if you want analytics. Add a consent banner first if required. | All pages | `ga4_id` |
| 17 | **Google Search Console access** (verification code, or add a team member), so indexing and real-user Core Web Vitals can be checked | — | `gsc_verification` |
| 18 | **Booked consultations**: these can only be tracked from your CRM or calendar, not from the website | — | — |
| 19 | **SMART, net metering and the MA state solar tax credit**: current terms could not be verified, because mass.gov blocks automated access. The three mass.gov links on /solar/smart-incentives/ also need a manual click-check. | Solar incentives page | `content.py` |
| 20 | **Authorize one test lead** on production after launch, to confirm the email reaches the owner inbox | — | — |
