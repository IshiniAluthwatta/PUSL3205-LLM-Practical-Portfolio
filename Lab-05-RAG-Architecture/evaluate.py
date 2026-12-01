"""Lab 05 comparative evaluation using actual retrieval and generation outputs."""
import csv
import json
import statistics
from pathlib import Path
from rag_pipeline import TOP_K
from multilingual_rag import LANGUAGES, MODES, ask_multilingual

ROOT = Path(__file__).resolve().parent
DATASET = ROOT / 'results' / 'evaluation_questions.csv'
OUTPUT = ROOT / 'results' / 'comparative_results.csv'
SUMMARY_OUTPUT = ROOT / 'results' / 'aggregate_metrics.csv'

REQUIRED_FIELDS = (
    'question_id', 'pair_id', 'language', 'question',
    'reference_answer', 'relevant_source_pages', 'answerable'
)


def _parse_bool(val: str) -> bool:
    normalized = str(val).strip().lower()
    if normalized in ('true', '1', 'yes', 'y'):
        return True
    if normalized in ('false', '0', 'no', 'n'):
        return False
    raise ValueError(f"Invalid Boolean value: {val!r}")


def _parse_page_ids(raw: str) -> list[str]:
    """Parses semicolon- or comma-separated source:page identifiers (e.g., 'handbook.pdf:12;handbook.pdf:13')."""
    if not raw or not raw.strip():
        return []
    sep = ';' if ';' in raw else ','
    return [item.strip() for item in raw.split(sep) if item.strip()]


def load_questions(path=DATASET):
    """Load UTF-8 CSV, validate columns and unique IDs. Use matched
    questions across languages and independently verified reference evidence.
    Separate answerable from unanswerable cases.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Evaluation dataset not found at: {path}")

    with path.open(mode='r', encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError("CSV file is empty or missing a header row.")

        missing = set(REQUIRED_FIELDS) - set(reader.fieldnames)
        if missing:
            raise ValueError(f"CSV is missing required columns: {sorted(missing)}")

        seen_ids = set()
        questions = []
        for row_num, row in enumerate(reader, start=2):
            if any(row.get(field) is None for field in REQUIRED_FIELDS):
                raise ValueError(f"Row {row_num}: incomplete CSV record.")
            if not row['question'].strip() or not row['pair_id'].strip():
                raise ValueError(f"Row {row_num}: question and pair_id must not be empty.")
            qid = row['question_id'].strip()
            if not qid:
                raise ValueError(f"Row {row_num}: empty question_id.")
            if qid in seen_ids:
                raise ValueError(f"Row {row_num}: duplicate question_id '{qid}'.")
            seen_ids.add(qid)

            lang = row['language'].strip()
            if lang not in LANGUAGES:
                raise ValueError(f"Row {row_num}: invalid language '{lang}'. Expected {LANGUAGES}.")

            is_answerable = _parse_bool(row['answerable'])
            gold_pages = _parse_page_ids(row['relevant_source_pages'])
            if is_answerable and not row['reference_answer'].strip():
                raise ValueError(f"Row {row_num} ({qid}): missing reference answer.")
            if is_answerable and not gold_pages:
                raise ValueError(f"Row {row_num} ({qid}): answerable question lacks relevant_source_pages.")

            questions.append({
                'question_id': qid,
                'pair_id': row['pair_id'].strip(),
                'language': lang,
                'question': row['question'].strip(),
                'reference_answer': row['reference_answer'].strip(),
                'relevant_source_pages': gold_pages,
                'answerable': is_answerable
            })

    if not questions:
        raise ValueError("Evaluation dataset contains no questions.")
    answerable_cnt = sum(1 for q in questions if q['answerable'])
    unanswerable_cnt = len(questions) - answerable_cnt
    print(f"Loaded {len(questions)} valid questions ({answerable_cnt} answerable, {unanswerable_cnt} unanswerable).")
    return questions


def run_experiment(questions):
    """Run direct and translated retrieval on matched questions, keeping
    parameters constant. Store ranked source/page IDs, translations, generated
    text, actual latency and errors per case. Define English baseline explicitly;
    do not count English direct retrieval as a distinct algorithm.
    """
    rows = []
    for q in questions:
        # Define English baseline explicitly; only run translated mode for non-English queries
        modes_to_run = ('direct',) if q['language'] == 'English' else MODES

        for mode in modes_to_run:
            condition = 'english_baseline' if q['language'] == 'English' else f"{q['language'].lower()}_{mode}"
            try:
                result = ask_multilingual(
                    question=q['question'],
                    language=q['language'],
                    mode=mode,
                    k=TOP_K
                )
                ranked_ids = [f"{s['source_file']}:{s['page']}" for s in result['sources']]
                rows.append({
                    'question_id': q['question_id'],
                    'pair_id': q['pair_id'],
                    'language': q['language'],
                    'mode': mode,
                    'condition': condition,
                    'answerable': q['answerable'],
                    'question': q['question'],
                    'retrieval_query': result['retrieval_query'],
                    'reference_answer': q['reference_answer'],
                    'relevant_source_pages': ';'.join(q['relevant_source_pages']),
                    'retrieved_source_pages': ';'.join(ranked_ids),
                    'generated_answer': result['answer'],
                    'retrieval_latency_ms': result['timing']['retrieval_ms'],
                    'generation_latency_ms': result['timing']['generation_ms'],
                    'total_latency_ms': result['timing']['total_ms'],
                    'error': '',
                    # Empty columns reserved for blind human evaluation (never fabricated)
                    'human_correctness': '',
                    'human_citation_support': '',
                    'human_abstention_accurate': ''
                })
            except Exception as exc:
                rows.append({
                    'question_id': q['question_id'],
                    'pair_id': q['pair_id'],
                    'language': q['language'],
                    'mode': mode,
                    'condition': condition,
                    'answerable': q['answerable'],
                    'question': q['question'],
                    'retrieval_query': '',
                    'reference_answer': q['reference_answer'],
                    'relevant_source_pages': ';'.join(q['relevant_source_pages']),
                    'retrieved_source_pages': '',
                    'generated_answer': '',
                    'retrieval_latency_ms': '',
                    'generation_latency_ms': '',
                    'total_latency_ms': '',
                    'error': f"{type(exc).__name__}: {exc}",
                    'human_correctness': '',
                    'human_citation_support': '',
                    'human_abstention_accurate': ''
                })
    return rows


def summarise(rows):
    """Calculate retrieval recall@5 using unique relevant source/page IDs,
    reciprocal rank, and latency; report no-answer cases separately. Include
    human-reviewed correctness, citation support and abstention. Do not score
    failed runs as successful or invent human-review labels.
    """
    conditions = sorted({r['condition'] for r in rows})
    summary_rows = []

    for cond in conditions:
        cond_rows = [r for r in rows if r['condition'] == cond]
        valid_rows = [r for r in cond_rows if not r['error']]
        failed_count = len(cond_rows) - len(valid_rows)

        answerable_rows = [r for r in valid_rows if _parse_bool(r['answerable'])]
        unanswerable_rows = [r for r in valid_rows if not _parse_bool(r['answerable'])]

        recalls = []
        reciprocal_ranks = []

        for r in answerable_rows:
            gold_set = set(_parse_page_ids(r['relevant_source_pages']))
            retrieved_list = _parse_page_ids(r['retrieved_source_pages'])[:TOP_K]
            unique_retrieved = set(retrieved_list)

            # Recall@5 using unique relevant source/page IDs
            recall = len(gold_set & unique_retrieved) / len(gold_set) if gold_set else 0.0
            recalls.append(recall)

            # Reciprocal Rank (1 / rank of first relevant hit)
            rr = 0.0
            for idx, item in enumerate(retrieved_list, start=1):
                if item in gold_set:
                    rr = 1.0 / idx
                    break
            reciprocal_ranks.append(rr)

        latencies = [float(r['total_latency_ms']) for r in valid_rows if r['total_latency_ms'] != '']

        # Aggregate human-reviewed scores only if annotated (never invent labels)
        reviewed_corr = [float(r['human_correctness']) for r in answerable_rows if r['human_correctness'] != '']
        reviewed_cite = [float(r['human_citation_support']) for r in answerable_rows if r['human_citation_support'] != '']
        reviewed_abst = [float(r['human_abstention_accurate']) for r in unanswerable_rows if r['human_abstention_accurate'] != '']

        summary_rows.append({
            'condition': cond,
            'total_cases': len(cond_rows),
            'successful_runs': len(valid_rows),
            'failed_runs': failed_count,
            'answerable_cases': len(answerable_rows),
            'unanswerable_cases': len(unanswerable_rows),
            f'mean_recall@{TOP_K}': round(statistics.mean(recalls), 4) if recalls else 'N/A',
            'mrr': round(statistics.mean(reciprocal_ranks), 4) if reciprocal_ranks else 'N/A',
            'mean_latency_ms': round(statistics.mean(latencies), 2) if latencies else 'N/A',
            'human_correctness_avg': round(statistics.mean(reviewed_corr), 4) if reviewed_corr else 'PENDING_REVIEW',
            'human_citation_support_avg': round(statistics.mean(reviewed_cite), 4) if reviewed_cite else 'PENDING_REVIEW',
            'unanswerable_abstention_avg': round(statistics.mean(reviewed_abst), 4) if reviewed_abst else 'PENDING_REVIEW'
        })

    return summary_rows


def _write_csv(filepath: Path, rows: list[dict]):
    if not rows:
        return
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with filepath.open(mode='w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def main():
    questions = load_questions()
    rows = run_experiment(questions)
    summary_rows = summarise(rows)

    # Export raw results and aggregate metrics separately
    _write_csv(OUTPUT, rows)
    _write_csv(SUMMARY_OUTPUT, summary_rows)

    print(f"\nRaw comparative results saved to: {OUTPUT}")
    print(f"Aggregate metrics saved to:      {SUMMARY_OUTPUT}\n")
    for s in summary_rows:
        print(json.dumps(s, ensure_ascii=False))


if __name__ == '__main__':
    main()