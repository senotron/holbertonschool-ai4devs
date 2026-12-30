def get_user_score_ratio(users, user_id):
    user = users.get(user_id)
    if user is None:
        return None
    score = user["score"]
    attempts = user["attempts"]
    if attempts == 0:
        return 0
    ratio = score / attempts
    return ratio

sample_users = {
    1: {"name": "Ali", "score": 50, "attempts": 5},
    2: {"name": "Leyla", "score": 0, "attempts": 0}
}
print(get_user_score_ratio(sample_users, 1))
print(get_user_score_ratio(sample_users, 2))
print(get_user_score_ratio(sample_users, 3))
