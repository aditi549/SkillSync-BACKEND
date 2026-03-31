from django.http import JsonResponse
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def recommend(request):
    user_skills = request.GET.get("skills", "")
    career_goal = request.GET.get("goal", "")
    user_profile = user_skills + " " + career_goal

    courses = pd.DataFrame({
        "Course_Name": [
            "Machine Learning",
            "Web Development",
            "Data Science",
            "Cloud Computing",
            "Cyber Security"
        ],
        "Skills": [
            "Python Machine Learning Data",
            "HTML CSS JavaScript Web",
            "Python Statistics Data Analysis",
            "AWS Cloud DevOps",
            "Networking Security Cyber"
        ],
        "Category": [
            "AI",
            "Web",
            "Data",
            "Cloud",
            "Security"
        ]
    })

    courses["combined"] = courses["Course_Name"] + " " + courses["Skills"] + " " + courses["Category"]

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([user_profile] + courses["combined"].tolist())

    similarity = cosine_similarity(vectors[0:1], vectors[1:])
    scores = similarity.flatten()

    courses["score"] = scores

    top_courses = courses.sort_values(by="score", ascending=False).head(5)

    user_skill_list = user_skills.split()
    career_skills = ["Python", "Machine Learning", "Statistics"]

    missing_skills = list(set(career_skills) - set(user_skill_list))

    return JsonResponse({
    "user_input": user_profile,
    "recommended_courses": top_courses["Course_Name"].tolist(),
    "scores": top_courses["score"].tolist(),
    "missing_skills": missing_skills
})