# bluefin-infra

Bluefin Analytics runs its staging environment on AWS from this repository: one Terraform file, `infra/main.tf`, no modules, no state in the repo.

In March the staging database was resized for a load test and never reverted. Nobody noticed until finance flagged a $1,900 line item six weeks later. From now on every change to this repository passes three checks before it can reach main: the Terraform file must be formatted and valid, the estimated monthly cost must stay inside the budget in `infra/pricing.json`, and every resource must carry an `Environment` and an `Owner` tag.
