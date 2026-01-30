import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def rank_resumes(job_desc, resume_file):
    df = pd.read_csv(resume_file)

    documents = [job_desc] + df["Resume_Text"].tolist()

    tfidf = TfidfVectorizer()
    tfidf_matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:]).flatten()

    df["Match_Score"] = similarity * 100
    df = df.sort_values(by="Match_Score", ascending=False)
    df["Rank"] = range(1, len(df) + 1)

    return df
