#!/usr/bin/env python3
"""Fail if files meant for the public repository contain unpublished RADNET result patterns.
Run before every commit: python3 scripts/check_public.py"""
import pathlib, re, subprocess, sys
R = pathlib.Path(__file__).resolve().parent.parent
BAN = [r'254 ?d', r'\b8\.3 ?mo', r'q ?= ?0\.049', r'HR 7\.01', r'0\.092', r'0\.127', r'0\.181', r'\b202 ?d', r'2,758', r'0\.279',
       r'10/12', r'patient \d+\b', r'necrosis[- ]positive', r'\b430 d', r'1,467', r'ELR HR', r'\bELR\b', r'eosinophil']
files = [p for p in R.rglob('*') if p.is_file() and '.git' not in p.parts and 'private' not in p.parts and p.parts[len(R.parts)] not in {'Literature','Evidence'}
         and p.suffix in {'.md', '.json', '.html', '.py', '.txt'} and p.name != 'check_public.py']
bad = []
for p in files:
    t = p.read_text(errors='ignore')
    for pat in BAN:
        for m in re.finditer(pat, t, flags=re.I):
            bad.append((p.relative_to(R), pat, t[max(0, m.start()-40):m.end()+40].replace('\n', ' ')))
if (R/'data/private').exists():
    tracked = subprocess.run(['git', 'ls-files', 'data/private'], cwd=R, capture_output=True, text=True).stdout.strip()
    if tracked: bad.append(('data/private', 'tracked', tracked))
for b in bad: print('BLOCKED', *b)
print('OK: no banned patterns' if not bad else f'{len(bad)} problem(s)')
sys.exit(1 if bad else 0)
