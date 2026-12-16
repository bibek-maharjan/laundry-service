# Laundry-service — Dhulaai website + web app

Date: 2026-12-15

## Live site

- Website: https://bibek-maharjan.github.io/laundry-service/
- Web app: https://bibek-maharjan.github.io/laundry-service/app/
- Partners: https://bibek-maharjan.github.io/laundry-service/partner/
- Hosting: GitHub Pages from public repo `bibek-maharjan/laundry-service`
  (branch `main`). To update: edit files, then
  `git add -A && git commit -m "..." && git push`.
- Meta ad creatives live in `marketing/` in the same repo.
- Local check: `python3 -m http.server 8765` in this folder, then
  http://127.0.0.1:8765/ (website), /app/ (web app), /partner/ (partners).

## Structure (two things, plus partner page)

1. **Website (`/`)** — public site for visitors: hero with two CTAs
   (Book a pickup / Estimate your price, both link into the web app),
   All prices list, Why choose Dhulaai, How it works, FAQs, trust promise.
   No booking form, no orders list, no dashboard inside the website.
2. **Web app (`/app/`)** — the booking app itself, with everything
   previously built into the app: estimate/book entry, one-screen-at-a-time
   wizard (Service → How much → Your details, tapping a service moves to
   the next screen automatically), direct booking form, and booking
   confirmation with live tracking (Booked → Picked up → Washing →
   Ready → Delivered). Deep links: `?mode=estimate`, `?mode=book`,
   `&service=washfold|express|washIron|dryclean`.
3. **Partner page (`/partner/`)** — separate link for laundry businesses:
   orders booked in the web app appear there; one-tap status updates
   show in the customer's confirmation tracking.

Shared code: `app.css` + `app.js` at repo root, loaded by all three pages.
No orders list ("Your orders") anywhere in the UI.

## Goal

Bibek does **not** run the laundry. The website + web app bring customers;
a partner laundry business does the cleaning:

> "Partner with me — this brings you customers. You wash, orders come
> to you here."

## Confirmed choices (2026-12-15)

- **Area & pricing:** Kathmandu. Wash-and-fold NPR 100/kg base
  (from `findings.md` screenshot: NPR 100/kg typical, NPR 115–220/kg local
  laundromats depending on speed/pickup).
- **Branding:** Bibek's own platform brand, not a partner's shop name.
  Name: **Dhulaai** ("washing" in Nepali).
- Product pages present Dhulaai as a real service — no internal labels.

## Target customers (from findings.md)

- Student-heavy neighbourhoods, dense apartments (water shortage, landlord
  drying restrictions, busy schedules — see `assets/2026-12-11-07-20-07.png`)
- Later: hotels/guest houses in Bhaktapur (not in v1)

## Features

Website:
1. Hero with Book / Estimate CTAs into the web app
2. All prices (tap a row to open the web app with that service selected)
3. Why choose Dhulaai (water/drying, 24h + express, clear confirmed prices,
   door pickup, separately washed loads, live tracking + pay on delivery)
4. Trust promise + FAQs + How it works

Web app:
5. Services & clear prices (per-kg and per-piece), no login
6. One-screen wizard: service (auto-advance on tap) → amount + pickup
   toggle with live total → booking form (name, phone, area, date, slot)
7. Confirmation + live status tracking, updated from the partner page

Partner page:
8. Dashboard: orders, kg, estimated revenue, pending pickups
9. Order list with one-tap status advance — updates customer tracking

## Rejected / deferred

- Marketplace with several laundries customer can choose between —
  rejected for v1: more confusing for a first pitch to one partner.
- Toggle combining customer + partner in one page — replaced by separate
  links (`/`, `/app/`, `/partner/`).
- Real accounts, payments, backend/sync — deferred until a real partner
  says yes. Data currently stored in the browser (localStorage).
- Owning/operating a laundry himself — rejected: this is a lead/order
  channel business, partner does the cleaning.

## Success check

1. Website → tap Book → web app wizard → book a pickup.
2. Open `/partner/` → same order is there.
3. Advance status on partner page → web app confirmation tracking updated.
4. Price estimator total matches the booked order estimate.
