def final_decision(rule_reasons, ml_flag):
    if rule_reasons:
        return "ERROR", rule_reasons

    if ml_flag == -1:
        return "SUSPICIOUS", ["ML anomaly detected"]

    return "OK", []
