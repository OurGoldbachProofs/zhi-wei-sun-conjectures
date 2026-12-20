"""Build self-contained arXiv source archives and PDFs with pdfLaTeX."""
from pathlib import Path
import gzip
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
import tempfile

root = Path(__file__).resolve().parent
entries = json.loads((root.parent / 'results.json').read_bytes())['results']
sequences = {row['oeis'] for row in entries}
# A sequence can have separate papers for different groups of conjectures.
codes = sorted(sequences | {src.parent.name for src in root.glob('A*-*/main.tex')
                            if src.parent.name.partition('-')[0] in sequences})


def build(code):
    src = root / code / 'main.tex'
    raw = src.read_bytes()
    if b'\\author{OurGoldbachProofs}' not in raw:
        raise ValueError('Missing organization credit')
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode='w', format=tarfile.USTAR_FORMAT) as archive:
        member = tarfile.TarInfo('main.tex')
        member.size = len(raw)
        archive.addfile(member, io.BytesIO(raw))
    packed = gzip.compress(buffer.getvalue(), mtime=0)
    with tempfile.TemporaryDirectory() as work:
        folder = Path(work)
        with tarfile.open(fileobj=io.BytesIO(packed), mode='r:gz') as archive:
            (folder / 'main.tex').write_bytes(archive.extractfile('main.tex').read())
        env = dict(os.environ, SOURCE_DATE_EPOCH='1797724800', FORCE_SOURCE_DATE='1')
        for _ in range(3):
            p = subprocess.run(['pdflatex', '-no-shell-escape', '-interaction=nonstopmode',
                                '-halt-on-error', 'main.tex'], cwd=work, env=env,
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if p.returncode:
                raise RuntimeError(p.stdout.decode(errors='replace')[-1050:])
        log = (folder / 'main.log').read_text(errors='replace')
        for ln in log.splitlines():
            if 'Overfull' in ln or 'Warning:' in ln:
                print(code, ln[:150])
        if re.search(r'undefined references|undefined citations|Missing character|multiply defined|Rerun to get', log, re.I):
            raise ValueError('Unresolved references or missing glyphs')
        pdf = folder / 'main.pdf'
        text = subprocess.check_output(['pdftotext', str(pdf), '-']).decode(errors='replace')
        if 'OurGoldbachProofs' not in ''.join(text.split()) or len(text) < 1200:
            raise ValueError('Check PDF text and author')
        pages = text.count('\f')
        print(code, pages, 'pages', len(text), 'characters', flush=True)
        (src.parent / f'{code}.pdf').write_bytes(pdf.read_bytes())
        (src.parent / f'{code}-arxiv.tar.gz').write_bytes(packed)


if __name__ == '__main__':
    failures = []
    for code in sys.argv[1:] or codes:
        if code not in codes:
            raise ValueError(code)
        try:
            build(code)
        except Exception as exc:
            print(code, exc, file=sys.stderr)
            failures.append(code)
    if failures:
        raise SystemExit('Failed: ' + ', '.join(failures))
    if not sys.argv[1:]:
        files = [path for code in codes for path in sorted((root / code).iterdir())
                 if path.suffix in {'.pdf', '.gz', '.tex'}]
        (root / 'SHA256SUMS').write_text(''.join(
            f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(root).as_posix()}\n'
            for f in files), encoding='ascii', newline='\n')
