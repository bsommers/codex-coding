def metrics(rows):
    def total(k):
        return sum(row.get(k, 0) for row in rows)

    def ratio(k, den):
        return total(k) / den if den else None

    return dict(
        acceptance=ratio("accepted", total("criteria")),
        first_pass=ratio("first_pass", len(rows)),
        regressions=total("regressions"),
        scope_violations=total("scope_violations"),
        interventions=total("interventions"),
        findings=total("findings"),
        rework_ratio=ratio("repairs", total("attempts")),
        tokens_per_verified=ratio("tokens", total("verified")),
        recovery=ratio("recovered", total("interruptions")),
        seconds=total("seconds"),
    )
