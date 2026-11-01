"""Send the approved Limepaper pitch, one personalised mail per recipient, via Zoho SMTP.

Dry-run by default (prints what would go out). Real send needs --send and env ZOHO_APP_PASSWORD
(a Zoho *app-specific password*, never the login password). Already-sent addresses in
outreach/sent_log.csv are skipped, so it is safe to re-run.

  python3 outreach/send_outreach.py                 # dry run, all recipients
  python3 outreach/send_outreach.py --send --limit 20   # real send, first 20 unsent
"""
import argparse, csv, os, random, re, smtplib, ssl, time
from email.message import EmailMessage
from pathlib import Path
import openpyxl

HERE = Path(__file__).parent
ROOT = HERE.parent
FROM = "raghav@limepaper.in"
SUBJECT = "Partnership proposal: investor-owned premium stone-paper manufacturing platform (Rajasthan)"
ATTACH = ["Limepaper_One_Pager_Partner.pdf", "Limepaper_Partner_Deck.pdf", "Limepaper_Complete_Plan.pdf"]
LOG = HERE / "sent_log.csv"
# competitors, IR/company-secretary-only inboxes, government schemes, a named individual's address
SKIP = {"Ston2Pack", "Taiwan Lung Meng Technology Co. Ltd", "Huhtamaki India", "Orient Paper & Industries",
        "Atal Incubation Centres (Atal Innovation Mission, NITI Aayog)", "Rajasthan iStart (DoIT&C)",
        "Andhra Paper", "Naini Papers"}
LINE = {
    "Investor (Funding)": "Given {c}'s investment focus, we thought this opportunity may be relevant to you.",
    "Packaging/Adjacent (JV)": "Given {c}'s presence in packaging and converting, we thought you could be a natural manufacturing or co-investment partner.",
    "Paper Mill (JV)": "Given {c}'s experience in paper and board manufacturing, we thought you could be a natural manufacturing or co-investment partner.",
}
BODY = """Dear {name},

{line}

I am Raghav Agarwal, founder of Limepaper. We are inviting a strategic partner to fund and own a premium stone-paper manufacturing platform in Rajasthan, which our team will initiate, build and operate.

Stone paper (about 80% marble/limestone waste) is natively waterproof and tear-resistant, uses almost no process water and roughly 76% less energy per tonne than wood-pulp paper. It serves premium stationery, carry bags, rigid-box wraps, pharma/FMCG cartons, labels and mailers, with a path to the mass market.

Structure in brief: the investor holds the majority; capital of approximately Rs 50 crore (indicative, to be finalised with advisors) is released in tranches, after a Rs 5 lakh market-validation stage (imported products placed with buyers, LOIs collected).

Attached are our one-pager, partner deck and complete plan. Would you be open to a 30-minute conversation? If another team is the right contact, I would be grateful if you could forward this.

Regards,
Raghav Agarwal
Founder, Limepaper
raghav@limepaper.in
"""
EMAIL_RE = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")

def recipients():
    seen, out = set(), []
    ws = openpyxl.load_workbook(ROOT / "JV/Limepaper_JV_Outreach_Targets.xlsx")["Targets"]
    rows = list(ws.iter_rows(values_only=True)); h = rows[0]
    for r in rows[1:]:
        d = dict(zip(h, r)); e = (d["Email"] or "").strip().lower()
        if d["Company"] in SKIP or not EMAIL_RE.match(e) or e in seen:
            continue
        seen.add(e); out.append((e, d["Company"], LINE[d["Group"]].format(c=d["Company"])))
    extra = ROOT / "JV/Limepaper_Oligarch_JV_Research.csv"  # add a "Send" column and put yes on rows to mail
    if extra.exists():
        for d in csv.DictReader(extra.open(encoding="utf-8")):
            e = (d.get("Official Email") or "").strip().lower()
            # many CSV emails are IR/secretarial/media desks: only rows the founder marks Send=yes go out
            if EMAIL_RE.match(e) and e not in seen and (d.get("Send") or "").strip().lower() == "yes":
                seen.add(e)
                out.append((e, d["Entity"], f"Given the {d['Group']} group's reach in manufacturing, packaging and sustainability, we thought this may be relevant to you."))
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--send", action="store_true"); ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    done = {r[0] for r in csv.reader(LOG.open())} if LOG.exists() else set()
    todo = [r for r in recipients() if r[0] not in done]
    if a.limit: todo = todo[:a.limit]
    print(f"{len(todo)} to send ({len(done)} already sent)")
    if not a.send:
        for e, c, l in todo: print(f"  would send -> {e}  [{c}]")
        return
    pw = os.environ["ZOHO_APP_PASSWORD"]
    with smtplib.SMTP_SSL("smtp.zoho.in", 465, context=ssl.create_default_context()) as s, LOG.open("a", newline="") as lf:
        s.login(FROM, pw); w = csv.writer(lf)
        for i, (e, c, l) in enumerate(todo):
            m = EmailMessage(); m["From"] = f"Raghav Agarwal <{FROM}>"; m["To"] = e; m["Subject"] = SUBJECT
            m.set_content(BODY.format(name=f"{c} Team", line=l))
            for f in ATTACH: m.add_attachment((HERE / f).read_bytes(), maintype="application", subtype="pdf", filename=f)
            try:
                s.send_message(m); w.writerow([e, c, time.strftime("%F %T")]); lf.flush(); print("sent", e)
            except smtplib.SMTPException as ex:
                print("FAILED", e, ex)
            if i < len(todo) - 1: time.sleep(random.uniform(60, 150))  # paced, avoids burst-spam flags

if __name__ == "__main__":
    main()
