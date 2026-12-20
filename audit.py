"""Verify archive integrity, then optionally replay isolated Lean checks."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent


def require(ok, name):
    if not ok:
        raise SystemExit(f'Check failed: {name}')


def verify():
    rows = json.loads((ROOT / 'results.json').read_bytes())['results']
    hashes = {}
    for line in (ROOT / 'SHA256SUMS').read_text().splitlines():
        digest, path = line.split('  ', 1)
        require(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, path)
        hashes[path] = digest
    require(len({r['id'] for r in rows}) == len(rows) == 24, 'task ids')
    for r in rows:
        path = r['entry_file'].removeprefix('lean/')
        require(hashes[path] == r['entry_sha256'], path)
        require(path == r['module'].replace('.', '/') + '.lean', path)
        require(r['status'] in ('proved', 'refuted'), r['id'])
        statement = r['statement']
        require(hashlib.sha256(statement.encode()).hexdigest() == r['statement_sha256'], r['id'])
        source = (ROOT / path).read_text(encoding='utf8')
        neg = '¬ ' if r['status'] == 'refuted' else ''
        header = f"theorem {r['decl_name']} : {neg}({statement}) :="
        require(''.join(header.split()) in ''.join(source.split()), r['id'])
    print(f'Checked {len(hashes)} files and {len(rows)} task records.', flush=True)
    return rows


def replay(r, built=False):
    # Keep independent submissions in separate environments to avoid name clashes.
    if not built:
        subprocess.run(['lake', 'build', r['module']], cwd=ROOT, check=True)
    neg = '¬ ' if r['status'] == 'refuted' else ''
    decl = r['decl_name']
    code = (f"import {r['module']}\n#check {decl}\n#print axioms {decl}\n"
            f"example : {neg}(\n{r['statement']}\n) := {decl}\n")
    if r['imports_grh_main']:
        code += '#check LFunction_ne_zero_of_half_lt_re\n#print axioms LFunction_ne_zero_of_half_lt_re\n'
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
        file = Path(tmp) / 'Audit.lean'
        file.write_text(code, encoding='utf8')
        command = ['lean'] if built else ['lake', 'env', 'lean']
        out = subprocess.run([*command, str(file)], cwd=ROOT,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding='utf8')
        print(out.stdout, flush=True)
        out.check_returncode()
        ax = re.findall(r'depends on axioms:\s*\[([^\]]*)\]', out.stdout)
        require(len(ax) + out.stdout.count('does not depend on any axioms') >= code.count('#print axioms'), decl)
        for group in ax:
            require(set(group.replace(',', ' ').split()) <= {'propext', 'Classical.choice', 'Quot.sound'}, group)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--lean', action='store_true')
    parser.add_argument('--built', action='store_true',
                        help='after lake build, run via lake env python3 audit.py --built')
    parser.add_argument('--task', help='one complete Goldbach task ID')
    args = parser.parse_args()
    rows = verify()
    if args.task:
        rows = [r for r in rows if r['id'] == args.task]
        require(rows, args.task)
    if args.lean or args.built:
        for row in rows:
            replay(row, args.built)
            print('PASS', row['id'], flush=True)
