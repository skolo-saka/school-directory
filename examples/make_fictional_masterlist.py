"""Generate fictional school-directory input; never use for a real import."""
import argparse
import csv
from pathlib import Path

HEADERS = ['NatEmis', 'Official_Institution_Name', 'Province', 'Phase_PED',
           'Status', 'Type_DoE', 'Town_City', 'LMunName', 'Email', 'Addressee']
PROVINCES = ('EC', 'FS', 'GP', 'KZN', 'LP', 'MP', 'NC', 'NW', 'WC')


def write_masterlist(path: Path, rows: int = 20000) -> None:
    if not 1 <= rows <= 99999:
        raise ValueError('rows must be between 1 and 99999')
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x', encoding='utf-8', newline='') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(HEADERS)
        for i in range(1, rows + 1):
            writer.writerow([f'9000{i:05d}', f'Fictional School {i:05d}',
                             PROVINCES[(i - 1) % len(PROVINCES)], 'PRIMARY SCHOOL',
                             'OPEN', 'ORDINARY SCHOOL', '', '', '', ''])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--rows', type=int, default=20000,
                        help='Number of fictional rows (default: 20000; smaller files are for parser tests)')
    args = parser.parse_args()
    try:
        write_masterlist(args.output, args.rows)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f'Wrote {args.rows} fictional records; dry-run validation only.')


if __name__ == '__main__':
    main()
