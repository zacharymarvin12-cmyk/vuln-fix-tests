# vfc paper v2 reproducibility package. Thin wrapper over run_all.sh (GNU make is NOT installed on this box; use ./run_all.sh). See REPRO.md.
PY := .venv/bin/python
export OMP_NUM_THREADS=1
export GIT_NO_LAZY_FETCH=1
export PYTHONDONTWRITEBYTECODE=1
.PHONY: all full full-all venv match test test-project smoke clean heads fetch-dry
all: $(PY)
	./run_all.sh
full: $(PY)
	./run_all.sh full
full-all: $(PY)
	FULL_N=all ./run_all.sh full
venv $(PY):
	uv venv --python 3.13.5 .venv && uv pip install --python $(PY) -r requirements.lock
match:
	nice -n 19 $(PY) check_match.py
test:
	./run_all.sh test
test-project:
	cd .. && nice -n 19 repro/$(PY) -m pytest -q -p no:cacheprovider test_a5.py test_common_confirm.py test_decide.py test_gate0.py test_sample_confirm.py
	cd ../depth && nice -n 19 ../repro/$(PY) -m pytest -q -p no:cacheprovider test_decide_depth.py test_e1_report.py test_e3.py test_e3_decide.py
smoke:
	cd .. && for m in go kill; do nice -n 19 repro/$(PY) run.py --smoke $$m | tail -1; done
	cd ../depth && for m in go kill; do nice -n 19 ../repro/$(PY) e1.py --smoke $$m | tail -1; done
clean:
	rm -rf work out
heads:
	./run_all.sh heads
fetch-dry:
	./fetch_data.sh
