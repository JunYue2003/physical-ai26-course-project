for P in "cup_v1 rollout_v1" "cup_v2 rollout_v2_100000" "cup_v3 rollout_v3_100000"; do
  set -- $P
  grep -q "Final success" outputs/$2.log || { echo "SKIP $2: not finished"; continue; }
  LOG=$(grep -o 'outputs/rollout/[0-9-]*\.jsonl' outputs/$2.log | tail -1)
  echo "##### $1 $LOG"
  uv run python scripts/store.py compare --store stores/$1 --spec my_specs/object_pose.ttl my_specs/image_augmentation.ttl --rollout-log $LOG
done 2>&1 | tee compare_all.log
cp compare_all.log results/
