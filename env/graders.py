def grade_response(task, action, state):
    score = 0.0

    if len(action.reply) > 20:
        score += 0.2

    if any(word in action.reply.lower() for word in ["sorry", "please", "understand", "help"]):
        score += 0.2

    if action.category == task["category"]:
        score += 0.3

    for kw in task["solution_keywords"]:
        if kw.lower() in action.reply.lower():
            score += 0.1


    if "Worst service ever" in task["input"] and action.action_type == "escalate":
        score += 0.2

    return max(0.0, min(1.0, score))
