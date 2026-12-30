mkdir -p results
cp -r train_act_v*.log verify_all.log my_specs stores outputs/rollout outputs/sheets results/
cp outputs/*.log results/
hf upload Jun1119/cup_results results --repo-type dataset
