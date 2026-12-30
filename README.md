# safarsaathi_kids

# SafarSaathi Kids 🚐🛡️
> **One trusted ride for every part of their day.**  
> School • Tuition • Sports in one monthly subscription — built specifically for dual-working parents.

**Theme:** Logistics | **Team:** GenX4.0 (MIT ADT University, Pune)

---

## 📌 Problem Statement
**How might working parents get their children to school, tuition, and sports safely and on time without leaving work?**

* **Timing Clash:** School, tuition, and sports rides frequently fall within or around office hours.
* **Safety Worry:** Parents often do not know the assigned driver or receive real-time verification when their child is picked up and dropped off.
* **Fragmented Travel:** Traditional school vans only cover school commutes, forcing parents to arrange separate transport for tuition and extracurricular activities (like football).

**Target Users:** Dual-working families with school-going children.

---

## 💡 Proposed Solution
**One subscription, one familiar driver, the whole after-school schedule.**

* **Shared Part-Time Driver:** Pools up to 4 children living nearby with matching schedules (or a separate private ride on request).
* **All-Activity Rides:** Covers school, tuition, football, and other extracurricular activities under one monthly or yearly plan.
* **Safety by Design:** Police-verified primary driver, a named backup driver, and a secure pickup verification code.
* **Parent Visibility:** Live ride tracking with instant pickup, drop-off, and delay alerts—plus automatic notifications if the driver takes a different route.

**Proposed Test Price:** ₹2,000 per child/month *(subject to driver quotes)*.

---

## 📱 App UI / UX Preview
Simple for parents, quick for drivers:
1. **Parent Home:** View the child's full daily ride schedule (school, tuition, sports) at a glance.
2. **Live Tracking:** Real-time map tracking with driver ETA, vehicle details, and route alerts.
3. **Subscription:** Manage monthly/yearly activity plans, shared pool status, and authorized handover receivers.
4. **Driver Pickup:** Fast 4-digit pickup OTP confirmation screen for verified boarding and drop-off.

---

## ✨ Key Innovation
**Built around the child's full day, not a single trip:**
* **Schedule-Based Routing:** Groups children by both location and timing across school, tuition, and sports—not just distance.
* **Trust Layer:** Same familiar driver, a pre-assigned named backup driver, an authorized receiver, and a pickup code at every handover.
* **Disruption Handling:** When a parent marks a class *Cancelled*, the route automatically updates and notifies the driver and other pooled families.

**Route Optimization Engine (`Google OR-Tools`):** `Cluster nearby homes` → `Match time windows` → `Order the stops`

---

## 🏗️ System Architecture & Workflow
```text
1. Parent adds child addresses & timings
                  │
                  ▼
2. Nearby children are grouped (OR-Tools)
                  │
                  ▼
3. Verified driver & named backup assigned
                  │
                  ▼
4. Pickup OTP code confirms boarding
                  │
                  ▼
5. Live GPS tracking & parent alerts
                  │
                  ▼
6. Drop confirmed & ride logged
