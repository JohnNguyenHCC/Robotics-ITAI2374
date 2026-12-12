#!/usr/bin/env python3
"""Visualize aggregate results transcribed from the PiDog writeup.

New portfolio support code, prepared with AI assistance on 2026-12-10.
This does not contain the original robot runtime or rerun its experiments.
Python 3.10+; standard library only.
"""
from __future__ import annotations

import argparse
import csv
import html
import json
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]


def load_counts(path: Path) -> list[dict]:
    """Reject invalid or duplicate aggregate records before computing rates."""
    with path.open(newline='', encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError(f'No observations in {path.name}')
    keys = set()
    for row in rows:
        key = (row['experiment'], row.get('model'), row['condition'])
        if key in keys:
            raise ValueError(f'Duplicate observation: {key}')
        keys.add(key)
        for field in ('attempts', 'successes', 'false_found'):
            if field in row:
                row[field] = int(row[field])
        total = row['attempts']
        if total <= 0:
            raise ValueError('Trial count must be positive')
        for field in ('successes', 'false_found'):
            if field in row and not 0 <= row[field] <= total:
                raise ValueError(f'{field} outside trial bounds: {key}')
        row['success_rate_pct'] = round(100 * row['successes'] / total, 4)
    return rows


def load_decisions(path: Path) -> list[dict]:
    with path.open(newline='', encoding='utf-8') as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError('No decision observations')
    for row in rows:
        for field in ('letter_accuracy_pct', 'words_accuracy_pct'):
            row[field] = float(row[field]) if row[field] else None
            if row[field] is not None and not 0 <= row[field] <= 100:
                raise ValueError('Accuracy outside 0-100 range')
    return rows


def svg_chart(title: str, subtitle: str, rows: list[tuple[str, float | None]],
              note: str) -> str:
    """Render accessible, dependency-free horizontal bars on a fixed 0-100 scale."""
    width, height = 960, 172 + 66 * len(rows)
    x0, chart_width = 280, 548
    esc = html.escape
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
           f'<title id="title">{esc(title)}</title>',
           f'<desc id="desc">{esc(subtitle + ". " + note)}</desc>',
           f'<rect width="{width}" height="{height}" fill="#f5f7fb"/>',
           '<g font-family="Arial, sans-serif" fill="#172b44">',
           f'<text x="30" y="37" font-size="23" font-weight="bold">{esc(title)}</text>',
           f'<text x="30" y="64" font-size="14">{esc(subtitle)}</text>']
    for tick in (0, 25, 50, 75, 100):
        x = x0 + chart_width * tick / 100
        svg.append(f'<text x="{x}" y="92" text-anchor="middle" font-size="12">{tick}%</text>')
    for i, (label, value) in enumerate(rows):
        y = 110 + 66 * i
        svg += [f'<text x="30" y="{y + 21}" font-size="15">{esc(label)}</text>',
                f'<rect x="{x0}" y="{y}" width="{chart_width}" height="30" rx="4" fill="#e0e7f0"/>']
        if value is not None:
            svg += [f'<rect x="{x0}" y="{y}" width="{chart_width * value / 100:.2f}" height="30" rx="4" fill="#216b91"/>',
                    f'<text x="{x0 + chart_width + 16}" y="{y + 21}" font-size="15">{value:.1f}%</text>']
        else:
            svg.append(f'<text x="{x0 + 12}" y="{y + 21}" font-size="14">Not available</text>')
    svg += [f'<text x="30" y="{height-25}" font-size="13">{esc(note)}</text>', '</g></svg>']
    return '\n'.join(svg) + '\n'


def analyze(data_dir: Path, output_dir: Path) -> dict:
    searches = load_counts(data_dir / 'search_trials.csv')
    recoveries = load_counts(data_dir / 'recovery_trials.csv')
    decisions = load_decisions(data_dir / 'decision_accuracy.csv')
    standalone = {r['condition']: r for r in recoveries
                  if r['experiment'] == 'standalone_recovery'}
    baseline = standalone['baseline']
    improved = standalone['general_code_recovery']
    if baseline['attempts'] != improved['attempts']:
        raise ValueError('Relative count comparison requires equal trial counts')
    if baseline['false_found'] <= 0:
        raise ValueError('False-claim reduction requires a positive baseline')
    increase = 100 * (improved['successes'] - baseline['successes']) / baseline['attempts']
    reduction = 100 * (baseline['false_found'] - improved['false_found']) / baseline['false_found']
    summary = {
        'provenance': 'Aggregate data transcribed from PiDog Find-and-Dance Plan, pp. 9-13.',
        'execution_scope': 'Arithmetic and chart generation only; no original experiments rerun.',
        'standalone_recovery_comparison': {
            'trials_per_condition': baseline['attempts'],
            'success_rate_increase_percentage_points': round(increase, 4),
            'false_claim_count_reduction_pct': round(reduction, 4),
            'hardware_outcome': 'Recovery disabled after poor physical-robot behavior.',
        },
        'early_search_observations': searches,
        'recovery_observations': recoveries,
        'decision_accuracy_reported': decisions,
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / 'metrics.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
    labels = {
        'baseline': 'Baseline code',
        'surprise_specific_rules': 'Rules per surprise',
        'general_code_recovery': 'General code recoveries',
        'llama3.2_3b_recovery': 'LLM recovery: llama 3B',
        'phi4_mini_recovery': 'LLM recovery: phi4-mini',
    }
    (output_dir / 'recovery_comparison.svg').write_text(svg_chart(
        'Search success in the standalone simulator',
        'Reported counts; 480 searches per condition. Source: writeup p. 12.',
        [(labels[key], row['success_rate_pct']) for key, row in standalone.items()],
        'Simulation only. Recoveries were disabled on the physical dogs after circular searches.'), encoding='utf-8')
    (output_dir / 'decision_comparison.svg').write_text(svg_chart(
        'Reported decision accuracy: letter answers',
        'Project-specific decision evaluation, labelled on a Mac. Source: writeup p. 10.',
        [(row['model'], row['letter_accuracy_pct']) for row in decisions],
        'qwen3 letter/strict-JSON result was unreadable; its missing value is not a zero score.'), encoding='utf-8')
    lines = ['# Reproduced arithmetic from reported results', '',
             'Generated by `code/analyze_results.py` using committed aggregate CSV transcriptions.',
             'No hardware, LLM, or original simulator was run.', '',
             '## Standalone recovery comparison', '',
             '| Condition | Found / trials | Success rate | False found |',
             '| --- | ---: | ---: | ---: |']
    for key, row in standalone.items():
        lines.append(f"| {labels[key]} | {row['successes']} / {row['attempts']} | {row['success_rate_pct']:.2f}% | {row['false_found']} |")
    lines += ['', f'General code recovery vs. baseline: **+{increase:.2f} percentage points** in search success;',
              f'**{reduction:.2f}% fewer false claims** by count, with equal trial totals.', '',
              'The separate integrated search loop reported 294 to 362 finds, with false claims 58 to 35.',
              'Do not merge these with the standalone observations.', '',
              '## Interpretation', '',
              'The November 18 classroom update disabled recovery on the physical dogs.',
              'Simulator gains did not establish better hardware behavior.',
              'Raw logs and the original experiment harness are unavailable in this package.', '']
    (output_dir / 'analysis_summary.md').write_text('\n'.join(lines), encoding='utf-8')
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data-dir', type=Path, default=PROJECT / 'data')
    parser.add_argument('--output-dir', type=Path, default=PROJECT / 'results')
    args = parser.parse_args()
    analyze(args.data_dir, args.output_dir)
    print(f'Generated reported-results summaries and charts in {args.output_dir}')
    print('Scope: aggregate arithmetic only; original robot software is not included.')


if __name__ == '__main__':
    main()
