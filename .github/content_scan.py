#!/usr/bin/env python3
"""Written by fleet-guards (install.py ci); change it there, not here.

The server-side copy of the fleet guard's record rules, run by the Content scan
workflow. For each commit a push or pull request brings it refuses: an author or
committer that is not the fleet identity, a contributor or attribution trailer in
the message, and a whole device address of a real form, a position or somebody's
email address in the message or in the lines the commit adds. Made-up forms pass:
a locally administered address (02:..), a position within a degree of 0, 0, an
address at example.com. Where the repository is a port of somebody else's
project (UPSTREAM is its public address), that project's own commits are left out:
they are its authors' work and already public. It reports the commit, the file and the kind, never the
text. It knows none of the owner's private terms; those stay with the local guard.
"""
import os
import re
import subprocess
import sys

IDENTITY = ('slickrick773', '24517520+slickrick773@users.noreply.github.com')
WEB_COMMITTER = 'noreply' + '@' + 'github.com'    # a merge made on GitHub itself; joined so no address sits whole here

# ---- the rules, word for word from guard.py (selftest.py ci checks they match) ----
TRAILER = re.compile(rb'(?:co-authored-by|signed-off-by|reviewed-by|tested-by|acked-by|reported-by|'
                     rb'suggested-by|assisted-by|created-by|generated-by|generated-with)\s*:|'
                     rb'generated\s+(?:with|by)', re.I)
ADDRESS = re.compile(rb'(?<![0-9A-Fa-f])(?<![0-9A-Fa-f]{2}[:-])[0-9A-Fa-f]{2}([:-])[0-9A-Fa-f]{2}'
                     rb'(?:\1[0-9A-Fa-f]{2}){4}(?![0-9A-Fa-f])(?![:-][0-9A-Fa-f]{2})')
ADDRESS_PLACEHOLDER = [0x00, 0x11, 0x22, 0x33, 0x44, 0x55]
POSITION = re.compile(rb'(?<![0-9.])(-?\d{1,3}\.\d{4,})[ \t]*,[ \t]*(-?\d{1,3}\.\d{4,})(?![0-9])')
POSITION_KEYED = re.compile(rb'\b(?:lat|latitude|lon|lng|long|longitude)\b["\']?[ \t]*[=:][ \t]*["\']?'
                            rb'(-?\d{1,3}\.\d{4,})(?![0-9])', re.I)
NMEA = re.compile(rb'(?<![0-9])(\d{2})\d{2}\.\d{2,},[NS],(\d{3})\d{2}\.\d{2,},[EW]')
# A model file's body is all coordinates: a pair of numbers there is a point on the part.
COORDINATES = re.compile(rb'\.(?:step|stp)$', re.I)
EMAIL = re.compile(rb'([A-Za-z0-9._%+-]+)@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})(?![A-Za-z0-9-])')
EMAIL_MADE_UP = re.compile(rb'(?:^|\.)(?:users\.noreply\.github\.com|example\.(?:com|org|net)|'
                           rb'[a-z0-9-]+\.(?:invalid|example|test|local)|invalid|example|test|local)$')
FILE_ENDINGS = set(b'png jpg jpeg gif svg webp bmp ico json js mjs ts css html py md txt bin zip gz '
                   b'cpp hpp ino csv yml yaml toml ini cfg'.split())
LICENCE_FILE = re.compile(rb'(?:^|/)(?:licen[cs]e|copying|notice|authors|contributors|unlicense|ofl)[^/]*$|'
                          rb'\.licen[cs]e$', re.I)
ATTRIBUTION = re.compile(rb'copyright|\(c\)|\xc2\xa9|@author|\bauthors?\b|\bmaintainers?\b', re.I)


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def real_address(m):
    o = [int(x, 16) for x in re.split(rb'[:-]', m.group(0))]
    return any(o) and not o[0] & 3 and o != ADDRESS_PLACEHOLDER


def real_position(m):
    lat, lon = float(m.group(1)), float(m.group(2))
    return abs(lat) <= 90 and abs(lon) <= 180 and (abs(lat) >= 1 or abs(lon) >= 1)


def real_email(m, data):
    local, domain = m.group(1).lower(), m.group(2).lower()
    if EMAIL_MADE_UP.search(domain) or local == b'git' or domain.rsplit(b'.', 1)[-1] in FILE_ENDINGS:
        return False
    start = data.rfind(b'\n', 0, m.start()) + 1
    end = data.find(b'\n', m.end())
    return not ATTRIBUTION.search(data[start:end if end >= 0 else len(data)])


def scan_records(data, path=b''):
    """A whole device address, a position or somebody's email address in new text."""
    require(not any(real_address(m) for m in ADDRESS.finditer(data)),
            'whole device address detected; content withheld '
            '(a made-up one is locally administered, such as 02:..)')
    require((COORDINATES.search(path) or not any(real_position(m) for m in POSITION.finditer(data)))
            and not any(1 <= abs(float(m.group(1))) <= 180 for m in POSITION_KEYED.finditer(data))
            and not any(int(m.group(1)) or int(m.group(2)) for m in NMEA.finditer(data)),
            'position detected; content withheld (a made-up one is within a degree of 0, 0)')
    if not LICENCE_FILE.search(path):
        require(not any(real_email(m, data) for m in EMAIL.finditer(data)),
                'email address detected; content withheld (a made-up one ends example.com)')


def added_by_file(patch, parents=1):
    """(path, added text) for each file in a patch. For a merge, given as a combined
    diff, only the lines that are new against every parent: what came in from either
    side was checked, or was already public, where it was written."""
    mark, out, path, lines, header = b'+' * parents, [], b'', [], False
    for l in patch.split(b'\n'):
        if l.startswith((b'diff --git ', b'diff --cc ', b'diff --combined ')):
            if lines:
                out.append((path, b'\n'.join(lines)))
            path = l.split(b' b/', 1)[-1] if l.startswith(b'diff --git ') else l.split(b' ', 2)[-1]
            lines, header = [], True
        elif l.startswith(b'@@'):
            header = False
        elif not header and l.startswith(mark):
            lines.append(l[parents:])
    if lines:
        out.append((path, b'\n'.join(lines)))
    return out

# ---- end of the rules ----


def git(*args):
    return subprocess.run(['git', *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout


def exists(rev):
    return subprocess.run(['git', 'cat-file', '-e', rev + '^{commit}'],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0


def upstream_tips():
    """The branch tips of the project this one is a port of, fetched fresh."""
    url = os.environ.get('UPSTREAM', '')
    if not url:
        return []
    git('fetch', '-q', '--no-tags', url, '+refs/heads/*:refs/upstream-scan/*')
    return git('for-each-ref', '--format=%(refname)', 'refs/upstream-scan').decode().split()


def commits():
    """The commits this run answers for, oldest first."""
    theirs = upstream_tips()
    before = os.environ.get('BEFORE', '')
    base, head = os.environ.get('PR_BASE', ''), os.environ.get('PR_HEAD', '')
    if base and head:
        spec = [head, '--not', base]
    elif os.environ.get('GITHUB_EVENT_NAME') == 'workflow_dispatch':
        spec = ['-n', '1', 'HEAD']
    elif before.strip('0') and exists(before):
        spec = ['HEAD', '--not', before]
    else:
        # A new branch or tag, or a rewritten branch: everything no other branch has.
        mine = 'refs/remotes/origin/' + os.environ.get('GITHUB_REF_NAME', '')
        others = [r for r in git('for-each-ref', '--format=%(refname)', 'refs/remotes/origin').decode().split()
                  if r != mine and not r.endswith('/HEAD')]
        spec = ['HEAD', '--not', *others]
    if theirs:
        spec = spec + ([] if '--not' in spec else ['--not']) + theirs
    return git('rev-list', '--reverse', *spec).decode().split()


def check(commit):
    found = []

    def records(where, text, path=b''):
        try:
            scan_records(text, path)
        except RuntimeError as e:
            found.append('%s: %s' % (where, e))

    who = git('show', '-s', '--format=%an%x00%ae%x00%cn%x00%ce', commit).rstrip(b'\n').decode('utf-8', 'replace').split('\x00')
    if tuple(who[:2]) != IDENTITY or (tuple(who[2:]) != IDENTITY and who[3] != WEB_COMMITTER):
        found.append('incorrect author or committer')
    message = git('show', '-s', '--format=%B', commit)
    if TRAILER.search(message):
        found.append('message: contributor or attribution trailer detected')
    records('message', message)
    parents = len(git('rev-list', '--parents', '-n', '1', commit).split()) - 1
    how = ['--cc'] if parents > 1 else ['--root']
    patch = git('diff-tree', *how, '--no-commit-id', '--unified=0', '-p', commit)
    for path, text in added_by_file(patch, max(parents, 1)):
        records(path.decode('utf-8', 'replace'), text, path)
    return found


if __name__ == '__main__':
    todo, bad = commits(), 0
    for c in todo:
        for line in check(c):
            bad += 1
            print('CHECK FAILED: %s %s' % (c[:9], line))
    print('content scan: %d commit%s checked, %d problem%s' % (len(todo), '' if len(todo) == 1 else 's', bad, '' if bad == 1 else 's'))
    sys.exit(1 if bad else 0)
