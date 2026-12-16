"use strict";
/* Dhulaai shared store: services, prices, orders, accounts (browser storage). */
window.DhulaaiStore = (function () {
  const SERVICES = {
    washfold:  { name: "Wash & fold",         desc: "Everyday clothes, washed, dried & folded. 24-hour delivery.", price: 100, unit: "kg",    max: 15 },
    express:   { name: "Express wash & fold", desc: "Same-day service when you are in a hurry. Pickup before noon.", price: 180, unit: "kg",    max: 15 },
    washIron:  { name: "Wash & iron",         desc: "Washed, dried and neatly ironed. Ready to wear.",             price: 150, unit: "kg",    max: 15 },
    dryclean:  { name: "Dry cleaning",        desc: "Coats, suits, delicate items — priced per piece.",              price: 200, unit: "piece", max: 20 },
  };
  const AREAS = ["Thamel", "Lazimpat", "Baneshwor", "New Baneshwor", "Patan / Lalitpur", "Kirtipur (students)", "Kalimati", "Boudha", "Other — tell us in notes"];
  const SLOTS = ["Today, morning", "Today, evening", "Tomorrow, morning", "Tomorrow, evening"];
  const STATUSES = ["Booked", "Picked up", "Washing", "Ready", "Delivered"];
  const PICKUP_FEE = 80, FREE_OVER = 500;
  const K_ORDERS = "dhulaai-orders-v2", K_ACCOUNTS = "dhulaai-accounts-v2", K_SESSION = "dhulaai-session-v2";

  const $ = id => document.getElementById(id);
  const money = n => "NPR " + Number(n).toLocaleString("en-IN");
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const digits = s => String(s || "").replace(/[\s-]/g, "");
  const validPhone = s => /^(\+977)?98\d{8}$/.test(digits(s));

  function calcTotal(serviceKey, amount, withPickup) {
    const subtotal = SERVICES[serviceKey].price * amount;
    const fee = withPickup && subtotal < FREE_OVER ? PICKUP_FEE : 0;
    return { subtotal, fee, total: subtotal + fee };
  }
  function qtyLabel(serviceKey, amount) {
    return SERVICES[serviceKey].unit === "kg" ? amount + " kg" : amount + (amount === 1 ? " piece" : " pieces");
  }
  function prettyDate(iso) {
    const d = new Date(iso + "T00:00:00");
    return isNaN(d) ? iso : d.toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short" });
  }
  function stepsHTML(idx) {
    return `<div class="steps">${STATUSES.map((s, i) => `<div class="step ${i <= idx ? "on" : ""}">${s}</div>`).join("")}</div>`;
  }
  function mapsLink(o) {
    if (o && o.lat != null && o.lng != null) return "https://www.google.com/maps/search/?api=1&query=" + o.lat + "," + o.lng;
    return null;
  }
  function orderCardHTML(o, opts) {
    opts = opts || {};
    const ml = mapsLink(o);
    return `
    <article class="order-card">
      <div class="order-head">
        <b>${esc(o.name)}</b><span class="oid">${esc(o.id)}</span>
        <span class="oamt">${money(o.amount)}</span>
      </div>
      <p class="order-meta">
        <span class="status-pill ${o.statusIndex === STATUSES.length - 1 ? "done" : ""}">${STATUSES[o.statusIndex]}</span><br>
        ${SERVICES[o.service] ? SERVICES[o.service].name : esc(o.service)} · ${qtyLabel(o.service, o.qty)} · ${o.pickup ? "Pickup & delivery" : "Drop-off"}<br>
        ${o.address ? esc(o.address) + "<br>" : ""}
        ${esc(o.area)} · ${prettyDate(o.date)}, ${esc(o.slot)}
        ${ml ? `<br><a href="${ml}" target="_blank" rel="noopener">View pinned location ↗</a>` : ""}
        ${o.notes ? "<br>“" + esc(o.notes) + "”" : ""}
      </p>
      ${stepsHTML(o.statusIndex)}
    </article>`;
  }

  /* orders */
  function seedOrders() {
    const today = new Date(); today.setHours(0, 0, 0, 0);
    const dstr = off => { const d = new Date(today); d.setDate(d.getDate() + off); return d.toISOString().slice(0, 10); };
    return [
      { id: "DH-1001", name: "Sarita Tamang", phone: "9841122334", email: "", area: "Kirtipur (students)", address: "Student hostel, Kirtipur", lat: null, lng: null, date: dstr(0), slot: SLOTS[0], service: "washfold", qty: 5, pickup: true, notes: "Hostel laundry, separate colours", amount: 500, statusIndex: 2, fresh: false, created: Date.now() - 3600e3 },
      { id: "DH-1002", name: "Hotel Himalaya Guest House", phone: "9801234567", email: "", area: "Thamel", address: "Thamel guest house", lat: null, lng: null, date: dstr(0), slot: SLOTS[1], service: "washIron", qty: 8, pickup: true, notes: "Bedsheets + guest clothes", amount: 1200, statusIndex: 1, fresh: false, created: Date.now() - 1800e3 },
      { id: "DH-1003", name: "Rohan KC", phone: "9869001122", email: "", area: "Baneshwor", address: "Baneshwor", lat: null, lng: null, date: dstr(0), slot: SLOTS[2], service: "express", qty: 2, pickup: true, notes: "Need it tonight for travel", amount: 440, statusIndex: 0, fresh: false, created: Date.now() - 600e3 },
    ];
  }
  function loadOrders() {
    try {
      const raw = localStorage.getItem(K_ORDERS);
      if (raw) { const p = JSON.parse(raw); if (Array.isArray(p)) return p; }
    } catch (e) {}
    const s = seedOrders();
    try { localStorage.setItem(K_ORDERS, JSON.stringify(s)); } catch (e) {}
    return s;
  }
  function saveOrders(list) { try { localStorage.setItem(K_ORDERS, JSON.stringify(list)); } catch (e) {} return list; }

  /* accounts */
  function loadAccounts() {
    try { const p = JSON.parse(localStorage.getItem(K_ACCOUNTS) || "[]"); return Array.isArray(p) ? p : []; } catch (e) { return []; }
  }
  function saveAccounts(list) { try { localStorage.setItem(K_ACCOUNTS, JSON.stringify(list)); } catch (e) {} }
  function getSession() {
    try {
      const email = localStorage.getItem(K_SESSION);
      if (!email) return null;
      return loadAccounts().find(a => a.email.toLowerCase() === email.toLowerCase()) || null;
    } catch (e) { return null; }
  }
  function setSession(email) { try { localStorage.setItem(K_SESSION, email); } catch (e) {} }
  function clearSession() { try { localStorage.removeItem(K_SESSION); } catch (e) {} }

  let toastTimer;
  function toast(msg) {
    const t = $("toast"); if (!t) return;
    t.textContent = msg; t.classList.add("show");
    clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove("show"), 3400);
  }

  return {
    SERVICES, AREAS, SLOTS, STATUSES, PICKUP_FEE, FREE_OVER,
    $, money, esc, digits, validPhone, calcTotal, qtyLabel, prettyDate,
    stepsHTML, mapsLink, orderCardHTML,
    loadOrders, saveOrders, loadAccounts, saveAccounts,
    getSession, setSession, clearSession, toast,
  };
})();
