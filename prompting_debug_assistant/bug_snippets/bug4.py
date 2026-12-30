def get_user_score_ratio(users, user_id):
    user = users[user_id]
    score = user["score"]
    attempts = user["attempts"]
    ratio = score / attempts
    return ratio

sample_users = {
    1: {"name": "Ali", "score": 50, "attempts": 5},
    2: {"name": "Leyla", "score": 0, "attempts": 0}
}
print(get_user_score_ratio(sample_users, 2))
print(get_user_score_ratio(sample_users, 3))
