# OrderLab — Python CI/CD 실습

오픈소스SW개발 Python CI/CD 실습 (Level 1~5)

## 실행 방법
```bash
python -m venv .venv
source .venv/Scripts/activate      # Windows Git Bash (macOS/Linux: source .venv/bin/activate)
python -m pip install -r requirements-dev.txt

ruff check .
ruff format --check .
python -m pytest -v
python -m pytest --cov=orderlab --cov-report=term-missing
python generate_report.py          # site/index.html 생성
```

## 구성
| Level | 기능 | 테스트 | 자동화 |
|---|---|---|---|
| 1 | subtotal | 정상 · 0 · 음수 | push → CI |
| 2 | final_total (할인 · 배송) | 경계값 49,999/50,000/50,001, 할인 -1%/101%, parametrize | 실패 시 차단 |
| 3 | CSV 매출 집계 | tmp_path, 빈 파일 · 없는 파일 · 잘못된 값, sample_csv fixture | coverage.xml artifact |
| 4 | 주문 API (FastAPI) | TestClient 201 / 200 / 404 / 422 | lint + test matrix (Ubuntu, Windows) |
| 5 | 정적 보고서 | 회귀 테스트 | PR = quality만, main push = quality 성공 후 Pages 배포 |

## 실패 재현 기록
- Level 1: 기댓값을 20,001로 바꿔 pytest 실패 확인 → 복구 / 미사용 import로 Ruff 실패 확인 → 복구
- Level 2: 배송비 조건 `<`를 `<=`로 바꿔 50,000원 경계 테스트 실패(CI에서 검출) → 복구
- Level 5: 테스트를 깨뜨린 PR에서 quality 실패 → deploy 미실행 확인 → 수정 후 PASS → main 병합 후 배포

## 배포 URL
- GitHub Pages: https://joyjoo22.github.io/orderlab-project/
