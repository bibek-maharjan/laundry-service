# Laundry-service — demo app to bring customers to a laundry business

Date: 2026-12-15

## Live demo

- URL: https://bibek-maharjan.github.io/laundry-service/
- Hosting: GitHub Pages from public repo `bibek-maharjan/laundry-service`
  (branch `main`, root `/`). To update: edit `index.html`, then
  `git add index.html && git commit -m "..." && git push`.
- Meta ad creatives live in `marketing/` in the same repo.

## Goal

Bibek does **not** run the laundry. He builds a customer-facing web app and
shows a working demo to an existing laundry business (third party who does
the cleaning):

> "Partner with me — this app brings you customers. You wash, orders come
> to you here."

The demo must convince the laundry owner, not just look nice to customers.

## Confirmed choices (2026-12-15)

- **Scope:** Customer booking app **+ laundry owner dashboard** in one demo.
  A booking made on the customer side appears instantly in the owner view,
  and the owner advancing the status updates the customer's tracking.
  That link is the pitch.
- **Area & pricing:** Kathmandu. Wash-and-fold NPR 100/kg base
  (from `findings.md` screenshot: NPR 100/kg typical, NPR 115–220/kg local
  laundromats depending on speed/pickup).
- **Branding:** Bibek's own platform brand, not a partner's shop name.
  Working name: **Dhulaai** ("washing" in Nepali).

## Target customers (from findings.md)

- Student-heavy neighbourhoods, dense apartments (water shortage, landlord
  drying restrictions, busy schedules — see `assets/2026-12-11-07-20-07.png`)
- Later: hotels/guest houses in Bhaktapur (not in v1 demo)

## v1 demo features

Customer side:
1. Services & clear prices (per-kg and per-piece), no login
2. Price estimator (service + kg + pickup → total, NPR)
3. Pickup booking: name, phone, area, date, time slot, notes
4. Order confirmation + live status tracking
   (Booked → Picked up → Washing → Ready → Delivered)

Partner side (toggle in the same app, labelled demo):
5. Dashboard: today's orders, kg, estimated revenue, pending pickups
6. Order list with one-tap status advance — updates customer tracking
7. Seed orders so the dashboard never looks empty in a pitch

## Rejected / deferred

- Marketplace with several laundries customer can choose between —
  rejected for v1: more confusing for a first pitch to one partner.
- Real accounts, payments, backend/sync — deferred until a real partner
  says yes. Demo stores data in the browser (localStorage).
- Owning/operating a laundry himself — rejected: this is a lead/order
  channel business, partner does the cleaning.

## Success check for the pitch demo

1. Book a pickup as a customer → switch to Partner view → same order is there.
2. Advance status in Partner view → switch back → customer tracking updated.
3. Price estimator total matches the booked order estimate.
