# Dhulaai — Requirements v2 (final structure)

Date: 2026-12-15
Status: **Awaiting Bibek's go-ahead to build from this file.**
Supersedes: `requirements.md` (v1), the website/web-app split attempt,
and earlier drafts of this file.

## The three surfaces (separate links, NO toggle anywhere)

Route naming: the booking web app lives at `/book/`, not `/app/` —
the page's job is booking, and "Book Now" → `/book/` matches what the
visitor came to do. `/app/` would imply a downloadable/logged-in app,
which guest booking deliberately is not. If the app later grows
profile/wallet/subscription features, `/app/` can become the umbrella
and `/book/` its booking entry.

### 1. Website — `/` — informational, brand first
Where people learn who we are. No booking form, no orders, no dashboard
inside the website.

- Hero: what Dhulaai is, Kathmandu laundry pickup, from NPR 100/kg
- **Book Now button** → goes to the web app (`/book/`). Always the
  customer app — there is no customer/client toggle.
- Who we are / how it works (book → pickup → washed & folded → delivered)
- **Before / After interactive slider** (inspired by thelaundrybagnepal.com,
  original clothes-themed version): drag the handle to compare a pile of
  dull/dirty laundry with the same clothes clean, bright and folded.
  Proof-of-quality section on the website only.
- Features & prices: wash & fold NPR 100/kg, express NPR 180/kg,
  wash & iron NPR 150/kg, dry cleaning NPR 200/piece; pickup NPR 80,
  free over NPR 500; 24-hour standard, express same-day
- **Why choose Dhulaai:** no water / no drying space in Kathmandu,
  door pickup & delivery, price confirmed on call before washing,
  clothes washed separately, pay on delivery (cash/online),
  live tracking for account holders
- Areas served, FAQs, trust promise (phone number goes here once live)
- **Testimonials section:** customer voices by first name + area
  (student hostel, apartment, guest house). Replace with real customer
  quotes after first orders — no invented full names or photos.

### 2. Customer web app — `/book/` — booking + optional account
Opened by the website's Book Now button. Always the customer side.

**Guest booking (no account needed):**
One screen at a time wizard:
1. Choose service — tapping goes to the next screen automatically
2. How much (kg/pieces stepper + pickup toggle) with live total
3. Your details form:
   - Name (required)
   - **Phone number (required)** — this is the main contact/verification
   - Email address (optional for guests; required to create an account)
   - **Map pin location (required)** — tap/drag the pin on the map,
     address text auto-filled and editable, plus landmark note field
   - Pickup date + time slot, notes for the laundry (optional)
4. Confirmation screen with the booking summary and tracking timeline

**Account & tracking — separate link (`/account/`):**
- Create account / log in (name, email, phone, password for now;
  phone OTP later — see false-customer section)
- Only after login: "My orders" with live status tracking
  (Booked → Picked up → Washing → Ready → Delivered)
- Guest orders made with the same phone number appear in the account
  once the customer logs in with that number

### 3. Partner portal — `/partner/` — separate link for the laundry client
Where the laundry business (the client who does the cleaning) manages
all orders. Reached by its own link, never by a toggle in the customer
app.

- Incoming orders from the web app (customer, phone, map-pin address,
  service, amount, slot, notes)
- Stats: orders, waiting pickups, kg, estimated revenue
- One-tap status advance → updates the customer's tracking
- Partner login added later with real accounts (same backend decision
  as customer accounts below)

## False / bad customers — decision

**Risk is real:** guest checkout with no account can attract fake
bookings (wrong/fake phone numbers, pranks), which waste a pickup trip.

**Decision: keep guest booking, don't force accounts upfront.**
Forcing sign-up before ordering kills conversion, especially from ads.
Instead, control fake orders at the phone number:

1. **Partner calls the phone number before pickup** (already our
   promise: "price confirmed on call before pickup"). No answer /
   wrong number → no pickup wasted. This alone stops most fakes.
2. **Phone OTP (SMS/WhatsApp) before launch of paid ads** — recommended
   next step once a real backend exists; order is only confirmed after
   the code is entered. Costs a little per SMS, saves wasted trips.
3. **Map pin** reduces wrong-address trips (driver/partner sees the
   exact location before leaving).
4. **Account is optional but valuable:** customers who create an
   account (verified email/phone) get tracking and faster rebooking;
   repeat/fake-prone numbers can be blocked by the partner later.

So: easy for genuine customers, a phone call stands between a fake
booking and any real cost.

## Location picker (Google Maps)

- Booking form includes an interactive map: tap to drop pin, drag to
  adjust, address fills in automatically (editable).
- **Google Maps needs an API key with billing enabled** (Bibek's
  Google account). Until a key is provided, the cleared-to-build
  fallback is OpenStreetMap/Leaflet (free, no key) behind the same UI —
  no fake "Google" label. Swap provider when the key exists.
- Pin coordinates are saved with the order and shown to the partner.

## Data / accounts — honest v1 limit

- No backend yet: accounts and orders are stored in the browser
  (localStorage) for now, shared across the three pages on the same
  origin — enough to show the full flow to a partner.
- Before real customers/ads: add a backend for accounts (auth),
  order sync between customer phone and partner phone, and OTP.
  This is a later step, not part of this rebuild.

## Confirmed choices

- Brand: **Dhulaai**, Kathmandu. Mobile-first for customers and the
  web app; website responsive for phone + desktop.
- No internal/trial wording anywhere in the product.
- No "Your orders" list on the website. Orders/tracking live only
  in the account area (`/account/`, after login).
- One primary **Book Now** on the website (estimate happens inside
  the web app flow at Step 2, total shown before the form).

## Out of scope for this rebuild

- Real backend, real login security, SMS OTP, online payment
- Google Maps API key setup (needs Bibek's Google/billing account)
- Bhaktapur/hotels coverage (later, with a partner there)
- Marketplace with multiple laundries to choose from

## Acceptance checks (after rebuild, before updating the live site)

1. Website loads as an informational page: who we are, features,
   why choose us, FAQs — and one Book Now that opens `/book/`.
2. No toggle anywhere; no orders list on the website.
3. Guest booking works with NO account: service → amount/total →
   form with map pin + phone → confirmation.
4. `/account/` link: create account/log in → orders booked with the
   same phone appear with live tracking.
5. `/partner/` link: same order appears; advancing status updates
   the customer's tracking in `/account/`.
6. No internal/trial wording anywhere; pricing NPR 100/kg base.
7. Phone-width first for website CTAs and web app; desktop usable.

## Open items for Bibek (defaults chosen so build isn't blocked)

- Google Maps API key: provide later, or stay on the free map fallback.
- OTP: add when backend arrives (after first partner signs).
- Public phone number for website/partner calls: add when available.
