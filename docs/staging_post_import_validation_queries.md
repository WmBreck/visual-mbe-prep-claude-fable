# Staging Post-Import Validation Queries

Replace `mbe_rules_2026_05_27_staging_001` with the actual `IMPORT_BATCH_ID`.

```sql
-- Row counts by staging table.
select 'staging_mbe_subjects' as table_name, count(*) from public.staging_mbe_subjects where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
union all
select 'staging_rule_families', count(*) from public.staging_rule_families where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
union all
select 'staging_rules', count(*) from public.staging_rules where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
union all
select 'staging_authorities', count(*) from public.staging_authorities where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
union all
select 'staging_rule_authorities', count(*) from public.staging_rule_authorities where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
union all
select 'staging_review_flags', count(*) from public.staging_review_flags where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
union all
select 'staging_review_flags_priority', count(*) from public.staging_review_flags_priority where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
union all
select 'staging_mvp_validation_queue', count(*) from public.staging_mvp_validation_queue where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
union all
select 'staging_mvp_blocker_triage', count(*) from public.staging_mvp_blocker_triage where import_batch_id = 'mbe_rules_2026_05_27_staging_001';

-- Review status preservation.
select review_status, count(*)
from public.staging_rules
where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
group by review_status
order by review_status;

-- Authority status preservation.
select authority_status, count(*)
from public.staging_rules
where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
group by authority_status
order by authority_status;

-- Taxonomy preservation.
select rule_type, count(*)
from public.staging_rules
where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
group by rule_type
order by rule_type;

-- Parent-child integrity should return zero rows.
select child.rule_id, child.parent_rule_id
from public.staging_rules child
left join public.staging_rules parent
  on parent.rule_id = child.parent_rule_id
 and parent.import_batch_id = child.import_batch_id
where child.import_batch_id = 'mbe_rules_2026_05_27_staging_001'
  and child.parent_rule_id is not null
  and parent.rule_id is null;

-- Rule-authority orphan check should return zero rows.
select ra.rule_id, ra.authority_id
from public.staging_rule_authorities ra
left join public.staging_rules r
  on r.rule_id = ra.rule_id
 and r.import_batch_id = ra.import_batch_id
left join public.staging_authorities a
  on a.authority_id = ra.authority_id
 and a.import_batch_id = ra.import_batch_id
where ra.import_batch_id = 'mbe_rules_2026_05_27_staging_001'
  and (r.rule_id is null or a.authority_id is null);

-- Review flag priority preservation.
select priority_group, count(*)
from public.staging_review_flags_priority
where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
group by priority_group
order by priority_group;

-- MVP blocker preservation.
select blocks_mvp_launch, count(*)
from public.staging_mvp_blocker_triage
where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
group by blocks_mvp_launch;

-- Confirm no rows are promoted.
select count(*) as promoted_rules
from public.staging_rules
where import_batch_id = 'mbe_rules_2026_05_27_staging_001'
  and is_promoted = true;
```
