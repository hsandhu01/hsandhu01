[![Harry Sandhu — Engineering Observatory](assets/observatory.svg)](https://sandhusoftware.com)

<a href="https://sandhusoftware.com">Portfolio ↗</a> · <a href="https://play.google.com/store/apps/dev?id=8529102782609623336">Google Play ↗</a> · <a href="mailto:admin@sandhusoftware.com">Contact ↗</a>

I build systems you can inspect, simulations you can experiment with, and software you can use.

## 01 / Selected work

<table>
<tr>
<td colspan="2" valign="top"><a href="https://github.com/hsandhu01/renewal-desk"><img src="assets/renewal-desk.svg" alt="Renewal Desk: A crash should never charge a customer twice." width="100%"></a><br><a href="https://github.com/hsandhu01/renewal-desk">Explore the billing system ↗</a> · <a href="https://github.com/hsandhu01/renewal-desk/blob/main/server/src/billing.ts">Inspect the payment flow ↗</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/hsandhu01/simulation-runtime"><img src="assets/simulation-runtime.svg" alt="Simulation Runtime: A retry should never charge twice." width="100%"></a><br><a href="https://github.com/hsandhu01/simulation-runtime">Inspect the system ↗</a></td>
<td width="50%" valign="top"><a href="https://hsandhu01.github.io/old-brass-brains/"><img src="assets/old-brass-brains.svg" alt="Old Brass Brains: An analog tide computer, rebuilt." width="100%"></a><br><a href="https://hsandhu01.github.io/old-brass-brains/">Turn the crank ↗</a> · <a href="https://github.com/hsandhu01/old-brass-brains">Source ↗</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://hsandhu01.github.io/aviarium/"><img src="assets/aviarium.svg" alt="Aviarium: Imaginary birds. Physically modeled voices." width="100%"></a><br><a href="https://hsandhu01.github.io/aviarium/">Play the instrument ↗</a> · <a href="https://github.com/hsandhu01/aviarium">Source ↗</a></td>
<td width="50%" valign="top"><a href="https://hsandhu01.github.io/venture-lab-portfolio/"><img src="assets/venture-lab-portfolio.svg" alt="Venture Lab: One seed. Every decision reproducible." width="100%"></a><br><a href="https://hsandhu01.github.io/venture-lab-portfolio/">Try the simulation ↗</a> · <a href="https://github.com/hsandhu01/venture-lab-portfolio">Source ↗</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/hsandhu01/signal-harbor"><img src="assets/signal-harbor.svg" alt="Signal Harbor: Know who had time to come back." width="100%"></a><br><a href="https://github.com/hsandhu01/signal-harbor">Explore the source ↗</a></td>
<td width="50%" valign="top"><a href="https://github.com/hsandhu01/release-ledger"><img src="assets/release-ledger.svg" alt="Release Ledger: Make rollout decisions inspectable." width="100%"></a><br><a href="https://github.com/hsandhu01/release-ledger">Inspect the policy ↗</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://github.com/hsandhu01/ghost-vault"><img src="assets/ghost-vault.svg" alt="GhostVault: Encrypt before the upload begins." width="100%"></a><br><a href="https://github.com/hsandhu01/ghost-vault">Inspect the encryption ↗</a></td>
<td width="50%" valign="top"><a href="https://github.com/hsandhu01/packet-lens"><img src="assets/packet-lens.svg" alt="PacketLens: Give invisible traffic a visible shape." width="100%"></a><br><a href="https://github.com/hsandhu01/packet-lens">Explore the source ↗</a></td>
</tr>
</table>

## 02 / Experiment of the week

<!-- WEEK:START -->
### What happens when you remove the moon?

Open **Old Brass Brains**, choose San Francisco, and disengage a wheel. Each wheel contributes one harmonic to the sum. Watch the trace change.

[Enter the experiment ↗](https://hsandhu01.github.io/old-brass-brains/) · [Inspect the prediction tests](https://github.com/hsandhu01/old-brass-brains/blob/main/test/predict.test.ts)
<!-- WEEK:END -->

<sub>The header plots the project’s NOAA prediction test fixture for San Francisco, June 1–3, 2019. Historical reference data, not a live forecast.</sub>

## 03 / One command. One effect.

![Local benchmark: 9,600 unique decisions; 50 duplicate receipts; 200 matching audits](assets/field-report.svg)

A player submits a move. The server saves it. The connection drops before the reply arrives.

I commit the receipt, event, and resulting state in one SQLite transaction. Retrying the same command returns the original receipt; reconnecting clients recover missed events.

[Inspect the transaction](https://github.com/hsandhu01/simulation-runtime/blob/main/src/store.mjs) · [Read the benchmark](https://github.com/hsandhu01/simulation-runtime/blob/main/reports/load-200.json)

<sub>Local loopback workload with 25 room workers; 200 total rooms processed, not 200 simultaneous rooms. This is not a production-capacity claim.</sub>

## 04 / On Google Play

<table>
<tr>
<td width="50%" valign="top"><a href="https://play.google.com/store/apps/details?id=com.sandhusoftware.moonhook"><img src="assets/moonhook.svg" alt="Moonhook on Google Play: Fish the Stars" width="100%"></a></td>
<td width="50%" valign="top"><a href="https://play.google.com/store/apps/details?id=com.sandhusoftware.threshold"><img src="assets/threshold.svg" alt="Threshold on Google Play: Deep Meditation" width="100%"></a></td>
</tr>
</table>

Also live: [Hindsight](https://play.google.com/store/apps/details?id=com.sandhusoftware.hindsight) · [Tag End](https://play.google.com/store/apps/details?id=com.sandhusoftware.tagend) · [Origami Storm](https://play.google.com/store/apps/details?id=com.sandhusoftware.origamistorm) · [Ink & Blacktop](https://play.google.com/store/apps/details?id=com.sandhusoftware.inkblacktop) · [Top Bins](https://play.google.com/store/apps/details?id=com.sandhusoftware.topbins) · [Brimful](https://play.google.com/store/apps/details?id=com.sandhusoftware.brimful) · [Totterdeck](https://play.google.com/store/apps/details?id=com.sandhusoftware.totterdeck)

## 05 / In the workshop

Latest public repository activity, refreshed daily.

<!-- ACTIVITY:START -->
- 2026-12-27 · Pushed code in [hsandhu01/NebulaWing_Squadron](https://github.com/hsandhu01/NebulaWing_Squadron)
- 2026-12-27 · Created a ref in [hsandhu01/renewal-desk](https://github.com/hsandhu01/renewal-desk)
- 2026-12-05 · Pushed code in [hsandhu01/field-beacon](https://github.com/hsandhu01/field-beacon)
- 2026-12-04 · Created a ref in [hsandhu01/knockline](https://github.com/hsandhu01/knockline)
<!-- ACTIVITY:END -->

## 06 / Background

B.S. in Computer Science · Full-Stack Software Engineering Certificate, App Academy · Currently pursuing a master’s in Computer Engineering.

---

**Harry Sandhu** · Engineering Observatory
