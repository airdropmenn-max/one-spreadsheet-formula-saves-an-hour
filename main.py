import os

ENTRY = """Google Sheets: paid-sales leaderboard in one cell, no pivot
Paste in E2 (comma separators):
=QUERY(A2:C1000,"select A, sum(C) where B='Paid' and A is not null group by A order by sum(C) desc label A 'Rep', sum(C) 'Paid total'",0)
Example rows 2-7 (A=Rep, B=Status, C=Amount):
Ana | Paid | 120
Ben | Paid | 80
Ana | Pending | 50
Ana | Paid | 30
Ben | Paid | 20
Cy | Pending | 999
Spills from E2:
Rep | Paid total
Ana | 150
Ben | 100
When to use: every Monday on a 1,000-row sales export: one paste replaces rebuilding the pivot, a SUMIF per rep and hand-sorting — an hour back weekly, updating as rows land.
Error checklist:
- Total too low: Amount stored as text like "$120" is skipped; strip the $ and format C as a number.
- Paid row missing: Status blank or "Paid " (trailing space) never equals 'Paid'; fix the cell, then lock B to a Paid/Pending dropdown.
- New sales missing: data passed row 1000 or the header entered the range; extend to A2:C5000, keep the row-2 start and final ,0."""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
