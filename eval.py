import csv, sys, requests

PASS_MARK = 0.8
rows = list(csv.DictReader(open("eval/golden.csv", encoding="utf-8")))
passed = 0

for row in rows:
    ans = requests.post("http://localhost:8000/chat",
                        json={"message": row["question"]}).json()["answer"]
    ok = all(w.lower() in ans.lower() for w in row["must_include"].split(";"))
    print("PASS" if ok else "FAIL", "|", row["question"])
    if not ok:
        print("     got:", ans)
    passed += ok

score = passed / len(rows)
print(f"score={score:.2f} ({passed}/{len(rows)})")
sys.exit(0 if score >= PASS_MARK else 1)