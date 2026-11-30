#!/bin/bash
# Run the prototype command once on each malformed input. Run from the bundle root:
#   python3 evidence/bad-input/make_bad_inputs.py
#   bash evidence/bad-input/run_bad_inputs.sh > evidence/bad-input/bad-input-log.txt 2>&1
D=evidence/bad-input
run() { echo "\$ $*"; "$@"; echo "exit: $?"; echo; }
run python3 src/bwr_toy.py --data $D/missing_file.json --random 2
run python3 src/bwr_toy.py --data $D/truncated_data.json --random 2
run python3 src/bwr_toy.py --data $D/short_inventory_data.json --random 2
run python3 src/bwr_toy.py --data $D/wrong_type_data.json --random 2
run python3 src/bwr_toy.py --data $D/out_of_range_kinf_data.json --random 2
run python3 src/bwr_toy.py --data $D/bad_control_mode_data.json --random 2
run python3 src/bwr_toy.py --data $D/missing_control_data.json --random 2
run python3 src/bwr_toy.py --keys $D/missing_keys.csv
run python3 src/bwr_toy.py --keys $D/empty_keys.csv
run python3 src/bwr_toy.py --keys $D/short_row_keys.csv
run python3 src/bwr_toy.py --keys $D/text_keys.csv
run python3 src/bwr_toy.py --keys $D/nan_and_out_of_range_keys.csv
