#!/usr/bin/env python3
"""Copy the maintenance starter into a Git repository without overwriting files."""
import argparse
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository', type=Path)
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--no-ci', action='store_true', help='skip the GitHub Actions workflow')
    args = parser.parse_args()
    target = args.repository.resolve()
    if not target.is_dir():
        parser.error('target must be an existing Git repository root')
    found = subprocess.run(['git', '-C', str(target), 'rev-parse', '--show-toplevel'],
                           capture_output=True, text=True)
    if found.returncode or Path(found.stdout.strip()).resolve() != target:
        parser.error('target must be the Git repository root (use git init for a new project)')
    template = Path(__file__).resolve().parent / 'template'
    workflow = Path('.github/workflows/repo-maintenance.yml')
    checker = Path('scripts/maintenance-docs.py')
    checker_available = False
    # Resolve the workflow's dependency before deciding whether to add the workflow.
    for source in sorted(template.rglob('*'), key=lambda p: (p.relative_to(template) != checker, p)):
        if not source.is_file():
            continue
        rel = source.relative_to(template)
        if rel == workflow:
            if args.no_ci:
                continue
            if not checker_available:
                print(f'SKIP   {rel} (kit checker unavailable; integrate CI manually)')
                continue
        dest = target / rel
        if any(p.is_symlink() or (p.exists() and not p.is_dir())
               for p in dest.parents if p != target and target in p.parents):
            print(f'SKIP   {rel} (unsafe or conflicting parent path)')
            continue
        if dest.exists() or dest.is_symlink():
            print(f'KEEP   {rel} (existing)')
            if rel == checker and not dest.is_symlink() and dest.is_file():
                checker_available = dest.read_bytes() == source.read_bytes()
            continue
        print(f'{"WOULD ADD" if args.dry_run else "ADD"} {rel}')
        if not args.dry_run:
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open('xb') as out:
                out.write(source.read_bytes())
        if rel == checker:
            checker_available = True
    print('Review the diff. If AGENTS.md or the PR template already existed, merge guidance manually if useful.')


if __name__ == '__main__':
    main()
