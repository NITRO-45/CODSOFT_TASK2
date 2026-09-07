

import matplotlib.pyplot as plt

movies = {
    "Inception": ["Sci-Fi", "Action", "Thriller"],
    "Interstellar": ["Sci-Fi", "Adventure", "Drama"],
    "The Dark Knight": ["Action", "Crime", "Drama"],
    "Avengers: Endgame": ["Action", "Sci-Fi", "Adventure"],
    "Titanic": ["Romance", "Drama"],
    "The Notebook": ["Romance", "Drama"],
    "John Wick": ["Action", "Thriller"],
    "The Matrix": ["Sci-Fi", "Action"],
    "Toy Story": ["Animation", "Comedy", "Family"],
    "Finding Nemo": ["Animation", "Adventure", "Family"]
}


def recommend(movie_name):
    if movie_name not in movies:
        return "Movie not found in database."

    selected_genres = set(movies[movie_name])
    recommendations = []

    for movie, genres in movies.items():
        if movie != movie_name:
            common = selected_genres.intersection(set(genres))
            score = len(common)

            if score > 0:
                recommendations.append((movie, score))

    
    recommendations.sort(key=lambda x: x[1], reverse=True)

    return recommendations[:5]


print("Available Movies:")
for movie in movies:
    print("-", movie)

choice = input("\nEnter your favorite movie: ")

result = recommend(choice)

print("\nRecommended Movies:")
if isinstance(result, str):
    
    print(result)
else:
    for movie, score in result:
        print(f"{movie} (Similarity Score: {score})")




# Add this visualization block below your existing code
if not isinstance(result, str) and result:
    movie_names = [item[0] for item in result]
    scores = [item[1] for item in result]

    plt.figure(figsize=(8, 4))
    plt.barh(movie_names, scores, color='skyblue')
    plt.xlabel('Similarity Score (Shared Genres)')
    plt.title(f'Top Recommendations for "{choice}"')
    plt.gca().invert_yaxis()  # Puts the highest score at the top
    plt.tight_layout()
    plt.show()