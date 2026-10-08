from sherlock_runtime import ForecasterOutput, ForecasterRole, HumanMode, PriorState, RuntimeMetadata, RuntimeSkeleton

run=RuntimeSkeleton(RuntimeMetadata("fr_example_001","sherlock_draft","5B.1-v0.1",human_mode=HumanMode.AUTONOMOUS))
run.establish_prior(PriorState(0.35,0.20,0.50,reference_class_ids=("rc_demo",),base_rate_ids=("br_demo",),transportability="moderate",main_uncertainty="regime transportability"))
run.add_current_evidence(("ev_001","ev_002"))
run.set_forecasters(
 ForecasterOutput(ForecasterRole.OUTSIDE_VIEW_CONSTRAINT,0.40,0.25,0.55,"Outside view moves modestly."),
 ForecasterOutput(ForecasterRole.MECHANISM_CHANGE,0.52,0.35,0.65,"Mechanism evidence supports a larger move.")
)
print(run.ledger.disagreement)
