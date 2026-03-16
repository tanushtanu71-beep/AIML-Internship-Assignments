'''

Goal: Recommend movies to a user based on what other similar users liked.

KNN Idea:

Find K users who are most similar to the current user (neighbors) based on their ratings.

Recommend movies that these neighbors liked but the current user hasn’t watched yet.

Features: Ratings of movies by users.

Output: List of recommended movies.
'''


users = {
    "Tanu": [1, 0, 1],
    "Kiran": [1, 1, 0],
    "Sandhya": [0, 1, 1],
    "You": [0, 0, 1]
}


def similarity(user1, user2):
    sim = 0
    for i in range(len(user1)):
        if user1[i] == user2[i]:
            sim += 1
    return sim

you_ratings = users["You"]
most_similar = None
max_sim = -1

for user, ratings in users.items():
    if user != "You":
        sim_score = similarity(you_ratings, ratings)
        if sim_score > max_sim:
            max_sim = sim_score
            most_similar = user

print("Most similar user to you:", most_similar)


recommendations = []
for i in range(len(you_ratings)):
    if you_ratings[i] == 0 and users[most_similar][i] == 1:
        recommendations.append(f"Movie {chr(65+i)}")  # Movie A, B, C

print("Recommended movies for you:", recommendations)

