"""make_table.py: prints the README test-question table from results/answers.csv (after your real-model run).
Run:  python make_table.py   then paste the output into README.md and type your 0-2 scores.
"""
import csv
import sys

rows = list(csv.DictReader(open('results/answers.csv', encoding='utf-8-sig')))
expected = {r['id']: r['expected_answer'] for r in csv.DictReader(open('questions.csv', encoding='utf-8-sig'))}


def short(text, n=140):
    text = ' '.join(text.split()).replace('|', '/')
    return text if len(text) <= n else text[:n].rstrip() + '...'


print('| # | Question | Covered? | Bot\'s answer | Expected | Correct (0-2) | Grounded (0-2) |')
print('|---|---|---|---|---|---|---|')
for r in rows:
    cov = f"yes, section {r['expected_section']}" if r['covered'] == 'yes' else 'no'
    print(f"| {r['id']} | {short(r['question'], 90)} | {cov} | {short(r['answer'])} | {short(expected[r['id']], 110)} |  |  |")
print(f"\nModel: {rows[0]['model']}", file=sys.stderr)
