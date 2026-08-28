hloooo me sanjuu 
welcome to sv bots


## PULSE — Full Problem Statement, Solution & Features

---

### Problem Statement

India has a massive gig and informal workforce — delivery riders, drivers, daily-wage laborers, small vendors, freelancers. Their income doesn't arrive like a salary. It comes in irregular amounts, on irregular days, with gaps in between. Many entered this kind of work after long stretches of unemployment, and most put in long hours just to sustain it.

Every financial system around them assumes the opposite: a fixed monthly paycheck. Banks use it for credit scoring. Budgeting apps use it for spending plans. Loan eligibility checks use it to decide who qualifies. Because this workforce doesn't fit that assumption, they're left out — no early warning when money is about to run short, no fair way to know how much loan they can actually handle, and no financial tool that speaks to their reality instead of ignoring it.

---

### Solution

PULSE is an AI financial copilot built specifically for irregular income. It studies a person's real income and spending pattern — not a fixed salary — and gives them two things banks and budgeting apps can't: an early warning before they run short on cash, and an honest answer to "how much loan can I actually afford," explained in plain language using their own numbers.

---

### Features

**Core (the actual project you build and defend):**

1. **Liquidity Risk Prediction**
   Predicts whether the user's balance will drop below a safe level — specifically, below 7 days' worth of their trailing-30-day average expenses — within the next 14 days. This is the early-warning engine everything else builds on.

2. **Income Stability Score**
   A 0–100 score showing how steady or volatile someone's income is, calculated from their income variance over time.

3. **Safe EMI Calculator**
   Figures out the maximum loan payment (EMI) a person could handle even in their worst realistic month — not their average month. This is what makes it trustworthy instead of just optimistic math.

4. **Recommended Loan Amount**
   Turns the Safe EMI into an actual loan range they could reasonably ask for.

5. **EMI-Aware Risk Warning**
   When a user considers a specific loan, PULSE re-runs the liquidity prediction *as if* that EMI were already being paid. If it would push them into risk territory, it warns them clearly — "this EMI is too high, you'd likely run short around day X" — instead of just approving or rejecting silently.

6. **Plain-Language Explain Layer**
   Lets the user ask "why" questions — like "why is my balance low this month?" — and get an answer grounded in their real numbers, not a generic tip.

7. **Synthetic, Research-Calibrated Data**
   Since no public dataset of real individual gig-worker transactions exists (for privacy reasons, it can't), PULSE uses synthetic data — clearly labeled as such — built using patterns from real published gig-economy research, not random numbers.

**Extra / Polish (built last, after core works, kept simple):**

8. **Consent Screen** — simulates how a real product would request financial data access, modeled on India's Account Aggregator framework, so the project shows awareness of real financial-data regulation.
9. **Onboarding Form** — basic details like occupation and loan purpose.
10. **Result Dashboard** — a clean visual screen showing income, stability score, safe EMI, and recommended loan.

---

### The Plan, In Order

1. Finish Python fundamentals (OOP, exceptions, file handling) — happening now, through the project itself
2. Build the synthetic data generator, grounded in real research
3. Clean and explore the data with Pandas
4. Build the ML model for liquidity risk prediction
5. Add the Safe EMI / loan recommendation logic on top
6. Connect EMI-aware warning (features 1 + 3 working together)
7. Add the plain-language explain layer
8. Build a simple working demo (Streamlit)
9. Add the extra polish features (consent screen, onboarding, dashboard)
10. Keep DECISIONS.md updated throughout, not written at the end
11. Deploy it live

You're at step 1, and the `Transaction` class you already wrote is the first real piece of step 2. This is the final, locked version — everything after this is building, not redesigning.