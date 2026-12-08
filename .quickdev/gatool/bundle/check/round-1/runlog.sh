# usage: runlog.sh '<command>'  -- runs in the copy root, logs "$ cmd" and output and exit code
C=/home/user/GeneticAlgorithms/.quickdev/gatool/rerun/round-1
LOG=/home/user/GeneticAlgorithms/.quickdev/gatool/bundle/check/round-1/check-log.txt
cd $C
{ echo; echo "\$ $1"; } >> $LOG
bash -c "$1" > /tmp/rl_out.txt 2>&1; rc=$?
cat /tmp/rl_out.txt >> $LOG
echo "[exit code $rc]" >> $LOG
cat /tmp/rl_out.txt | tail -${TAILN:-40}; echo "[exit code $rc]"
