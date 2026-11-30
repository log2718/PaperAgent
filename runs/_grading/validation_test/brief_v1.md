# Grading brief, batch v1

Need: grade every candidate answer in one batch of 5 questions on the 0/1/2 rubric. The answers come from a research-paper question-answering system. You are not told where any candidate came from, and you must not try to find out. Grade each candidate on its own against the reference answer, never against the other candidates.

Steps
1. Read /Users/liyanle/Desktop/NYU/26 fall/Research/VIP RAG Research/PaperAgent/evaluation/grading_rubric.md in full. It is the only standard.
2. Read /private/tmp/claude-501/deck/valtest/batch_v1.jsonl. Each line is one question with its reference answer, `notes` (grader guidance: read it), `gold_evidence`, `gold_sql_result`, and `candidates` (label, answer, retrieved pages, a mechanical `citation_check`, and the SQL for table questions).
3. For each candidate: list the reference's key points, mark each present, missing or wrong, check the sources (citation_check and gold_evidence), then score.
4. Write one JSON object per candidate, one per line, to /private/tmp/claude-501/deck/valtest/grades_v1.jsonl with exactly the fields question_id, label, score, failure_mode, missing_points, wrong_claims, citation_issues, rationale. The rubric gives the allowed values and the consistency rules.
5. Run (keep the quotes)
   "/Users/liyanle/Desktop/NYU/26 fall/Research/VIP RAG Research/PaperAgent/.venv/bin/python" "/Users/liyanle/Desktop/NYU/26 fall/Research/VIP RAG Research/PaperAgent/src/grade.py" check /private/tmp/claude-501/deck/valtest/grades_v1.jsonl --packets /private/tmp/claude-501/deck/valtest/batch_v1.jsonl
   and fix every problem it prints. It must end with "0 problems".

Constraints: open only the two input files named above (the rubric and the batch). Do not open anything else under /Users/liyanle/Desktop/NYU/26 fall/Research/VIP RAG Research/PaperAgent, nor any other file in /private/tmp/claude-501/deck/valtest/. Do not change any file except your output file, do not edit code.

Report: how many candidates you graded, the output of the check command, and every candidate where you were unsure (question_id, label, why).
