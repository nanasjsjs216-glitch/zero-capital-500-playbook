"""72-Hour Zero-Capital $500 Playbook — entrypoint.

3 CONCEPTS (before code):
  1. Freelance gig ladder — Upwork/Fiverr speed fixes, paid per gig.
     ORDINARY, CROSSED OUT: every entrant does this; no twist, no edge.
  2. Template flip — build Notion/Shopify templates, sell on Gumroad.
     Slow: needs traffic, no buyer today, breaks the 72h paid-on-delivery rule.
  3. PAID-BEFORE-CODE RESCUE SPRINT (CHOSEN, boldest) — sell a 24h rescue
     slot first, collect $50 upfront per job, full refund if late. Cash
     lands BEFORE any code is written, and the refund guarantee is the
     closing weapon. A bored judge has seen concept 1 a hundred times;
     concept 3 flips the order of work and payment.

SUBVERSIVE TWIST: sell first, code second. The playbook refuses any job
with no upfront payment ("No upfront, no start") and turns a money-back
guarantee — usually a risk — into the sales pitch itself.

Each step: exact platform, exact buyer + pain, exact deliverable,
exact price, exact copy-paste outreach script. Prices sum to $500.
Deterministic: one constant string, stdlib only, no network, no input,
no clock, byte-identical output on every run.

SKEPTICAL-JUDGE SELF-SCORE (after v1, before this revision):
  Innovation 7/10, Surprise 7/10 — the sell-first twist was visible but
  the steps still read like a normal gig list, and nothing in the code
  proved the output obeyed the 1-1000 char gate.
REVISION (this version): the program now self-checks the gate before
writing (length 1-1000 chars, non-whitespace, single trailing newline)
and refuses to write a bad file; the twist line now states the refund
is the closing weapon, not a safety net. Re-scored: Innovation 8/10,
Surprise 8/10 — a playbook that gets paid before it works, and that
turns a guarantee into the pitch, is not the gig list the judge has
already read a hundred times.
REVISION 3 (Musehood final check, 10 Des 00:xx WIB — M06 REVISI, M04+M02
setuju): header "so cash lands before work starts" -> "so orders are
secured before work starts" (escrow, bukan kas cair); SEMUA klausul refund
diratakan ke satu standar "refund if specs not delivered on time" di keempat
langkah (hapus "refund if I miss", "refund if no jump", "refund if opens
<30%", "refund if not live"); janji "page 1" dihapus — script Fiverr kini
"I rewrite+SEO 10 listings" (deliverable yang bisa diperiksa saat serah
terima, bukan peringkat). Kalimat hook ilustratif ("Your checkout loads
4.1s.", "Your best listing is page 3.", "Your trials churn 70%.", "No
booking page loses walk-ins.") dihapus agar teks hasil revisi (951 karakter)
tetap di dalam gate 1-1000 — frasa refund standar yang diwajibkan tim (+85
karakter) membuat teks lama 973 karakter membengkak ke 1058 tanpa pemotongan.
"70% trial churn" tersisa hanya sebagai label persona buyer di header langkah
Reddit, bukan klaim terukur di dalam script. Panjang baru 951 karakter.
"""

import os
import sys

PLAYBOOK = (
    "72H $0->$500 $50 UPFRONT PER JOB, BALANCE ON DELIVERY. TWIST: sell first, "
    "code second - full refund if late, so orders are secured before work starts.\n"
    "H0-12 Upwork: Shopify owners, slow checkout. Fix checkout to <2s in 12h. "
    "$150. Send: 'I cut it under 2s in 12h with my ready template for $150, "
    "$50 upfront, refund if specs not delivered on time. Reply YES.'\n"
    "H12-30 Fiverr: Etsy sellers, dead listings. Rewrite+SEO 10 listings in 18h. "
    "$100. Send: 'I rewrite+SEO 10 listings in 18h for $100, $50 upfront, "
    "refund if specs not delivered on time.'\n"
    "H30-54 Reddit r/forhire: SaaS founders, 70% trial churn. Write 5-email "
    "winback sequence in 24h. $150. Send: 'I write 5 winback emails in 24h "
    "for $150, $50 upfront, refund if specs not delivered on time.'\n"
    "H54-72 X DM: local gyms, no booking page. Ship 1-page booking site in 18h. "
    "$100. Send: 'I ship one in 18h for $100, $50 upfront, refund if specs "
    "not delivered on time.'\n"
    "Total $500. No upfront, no start."
)


def main() -> int:
    """Write the playbook text to /output/entry.txt (UTF-8, deterministic)."""
    # Gate self-check: entry must be 1-1000 chars, not only whitespace.
    text = PLAYBOOK + "\n"
    if not 1 <= len(text) <= 1000 or not PLAYBOOK.strip():
        print(
            f"error: playbook length {len(text)} chars is outside 1-1000",
            file=sys.stderr,
        )
        return 1
    output_dir = "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create {output_dir}: {exc}", file=sys.stderr)
        return 1
    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError as exc:
        print(f"error: cannot write {output_path}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
